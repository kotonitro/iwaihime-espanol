#!/usr/bin/env python3
"""Recompila patch/1.m a partir de data/translations_es.jsonl."""

import argparse
import ctypes
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DLL_PATH = ROOT / "tools" / "liblzss64.dll"
DEFAULT_JSONL = ROOT / "data" / "translations_es.jsonl"
DEFAULT_OUT = ROOT / "patch" / "1.m"


def get_lzss():
    dll = ctypes.CDLL(str(DLL_PATH))
    dll.lzss_encode.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t]
    dll.lzss_encode.restype = ctypes.c_size_t
    dll.lzss_decode.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t]
    dll.lzss_decode.restype = ctypes.c_size_t
    return dll


def decode_lzss(dll, data: bytes) -> bytes:
    rawsize = int.from_bytes(data[0:4], "little", signed=False)
    bufsrc = (ctypes.c_char * (len(data) - 4)).from_buffer(bytearray(data), 4)
    bufdst = (ctypes.c_char * rawsize)()
    dstsize = dll.lzss_decode(bufsrc, bufdst, len(data) - 4)
    if dstsize != rawsize:
        raise ValueError(f"Error al descomprimir LZSS: {dstsize} != {rawsize}")
    return bufdst.raw[:dstsize]


def encode_lzss(dll, raw: bytes) -> bytes:
    bufsrc = (ctypes.c_char * len(raw)).from_buffer(bytearray(raw))
    bufdst = (ctypes.c_char * (len(raw) * 2 + 1024))()
    dstsize = dll.lzss_encode(bufsrc, ctypes.c_char_p(ctypes.addressof(bufdst) + 4), len(raw))
    bufdst[0:4] = int.to_bytes(len(raw), 4, "little", signed=False)
    return bytes(bufdst[: dstsize + 4])


def extract_sec4(dll, m_path: Path) -> bytes:
    raw = decode_lzss(dll, m_path.read_bytes())
    hdr = struct.unpack("<16I", raw[:64])
    return raw[hdr[12] :]


def build_m_raw(sections: list[list[str]], sec4: bytes) -> bytes:
    sec_blobs = []
    for strings in sections:
        n = len(strings)
        header_size = n * 4
        offs = []
        body = bytearray()
        for s in strings:
            offs.append(header_size + len(body))
            body.extend(s.encode("utf-8") + b"\x00")
        total_len = header_size + len(body)
        pad = (16 - (total_len % 16)) % 16
        body.extend(b"\x00" * pad)
        sec_blobs.append(struct.pack(f"<{n}I", *offs) + bytes(body))

    sec_blobs.append(sec4)
    cur = 64
    hdr_vals = []
    for b in sec_blobs:
        hdr_vals.extend([cur, 0, 0, 0])
        cur += len(b)
    return struct.pack("<16I", *hdr_vals) + b"".join(sec_blobs)


def main():
    parser = argparse.ArgumentParser(description="Compila el parche en español (1.m) para Iwaihime (Steam).")
    parser.add_argument("--input", type=Path, default=DEFAULT_JSONL, help="Archivo JSONL con las traducciones.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUT, help="Ruta de salida para 1.m.")
    parser.add_argument("--base-m", type=Path, default=DEFAULT_OUT, help="Archivo 1.m base del cual leer la cola binaria sec4.")
    args = parser.parse_args()

    dll = get_lzss()
    sec4 = extract_sec4(dll, args.base_m)

    sections = [[], [], []]
    with args.input.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            text = rec["es"].replace("\r\n", "%N").replace("\n", "%N")
            sections[rec["sec"] - 1].append(text)

    raw = build_m_raw(sections, sec4)
    encoded = encode_lzss(dll, raw)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(encoded)

    # Verificación de integridad
    decoded = decode_lzss(dll, encoded)
    assert len(decoded) == len(raw), "Error en la verificación LZSS."
    print(f"OK: {sum(len(s) for s in sections)} líneas compiladas en {args.output} ({len(encoded)} bytes).")


if __name__ == "__main__":
    main()
