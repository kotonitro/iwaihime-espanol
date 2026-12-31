# Iwaihime — Parche de traducción al español (Steam)

Parche completo de localización al **español neutro y literario** para la novela visual ***Iwaihime*** (versión mundial de Steam), traduciendo las **20.808 líneas** de diálogos, narración y nombres de personajes.

> **Nota legal:** Este repositorio **no** incluye el juego ni archivos originales con derechos de autor. Necesitas poseer una copia legal de *Iwaihime* en Steam para aplicar el parche.

---

## Instalación rápida (Windows — recomendada)

No necesitas instalar Python ni programas adicionales.

1. Descarga este repositorio haciendo clic en **Code → Download ZIP** (o desde la sección **Releases**) y descomprímelo en cualquier carpeta.
2. Haz doble clic en **`instalar_parche.bat`**.
   - El instalador busca automáticamente tu carpeta de *Iwaihime* en Steam.
   - Si está en otra ruta, simplemente arrastra la carpeta del juego (donde se encuentra `iw.exe`) a la ventana y pulsa **Enter**.
   - Automáticamente guarda una copia de seguridad del archivo original en `data\l\1.m.orig`.
3. Abre **Iwaihime** desde Steam y asegúrate de tener seleccionado el idioma **English** (el parche reemplaza la pista de texto inglesa por la traducción al español).

---

## Instalación manual (Windows / Steam Deck / Linux)

1. Abre la carpeta de instalación del juego:
   - En Steam: clic derecho en **Iwaihime** → **Administrar** → **Ver archivos locales**.
2. Entra en la subcarpeta `data/l/`.
3. Haz una copia de seguridad de `1.m` (por ejemplo, renómbralo a `1.m.orig`).
4. Copia el archivo **`patch/1.m`** de este repositorio dentro de `data/l/`.
5. Inicia el juego en idioma **English**.

---

## Cómo desinstalar el parche

- **Automático (Windows):** ejecuta **`desinstalar_parche.bat`**.
- **Manual / Steam:** restaura tu copia `1.m.orig` a `1.m`, o en Steam haz clic derecho en *Iwaihime* → **Propiedades** → **Archivos instalados** → **Verificar integridad de los archivos del juego**.

---

## Cómo editar textos y recompilar el parche (colaboradores)

Si encuentras algún error tipográfico, concordancia de género o frase mejorable, puedes editar directamente el texto y regenerar `patch/1.m`:

### Requisitos
- Windows 64-bit y **Python 3.10+** (no requiere dependencias externas).

### Pasos
1. Edita las líneas que quieras corregir en **`data/translations_es.jsonl`** (UTF-8, una línea JSON por cadena).
   - **Reglas técnicas del motor:**
     - `⑳` representa las comillas dobles (`"`). Debe aparecer siempre en pares balanceados.
     - `⑲` representa el símbolo literal de porcentaje (`%`).
     - `%N` representa un salto de línea interno (no uses saltos de línea reales `\n` dentro del texto).
   - Consulta **`data/glossary.json`** para mantener coherencia en nombres de personajes y terminología folclórica.
2. Recompila el archivo binario ejecutando desde la raíz del repositorio:
   ```bash
   python tools/build_patch.py
   ```
3. Copia el nuevo `patch/1.m` a tu juego (o ejecuta de nuevo `instalar_parche.bat`).
4. ¡Abre un *Pull Request* o *Issue* con tus mejoras!

---

## Estructura del repositorio

```text
iwaihime-espanol/
├── instalar_parche.bat      # Instalador automático con respaldo (Windows)
├── desinstalar_parche.bat   # Restaura el archivo 1.m original
├── patch/
│   └── 1.m                  # Parche compilado listo para usar (20.808 líneas)
├── data/
│   ├── translations_es.jsonl # Corpus editable en español (UTF-8)
│   └── glossary.json         # Glosario de personajes y términos folclóricos
└── tools/
    ├── build_patch.py        # Compilador JSONL -> 1.m con verificación LZSS
    └── liblzss64.dll         # Biblioteca de compresión LZSS
```

---

## Créditos

- **Motor y formato de compresión LZSS:** basado en las herramientas de código abierto [MishaIac/iwaihime-tool](https://github.com/MishaIac/iwaihime-tool) y [YuriSizuku/GalgameReverse](https://github.com/YuriSizuku/GalgameReverse) (`liblzss64.dll`).
- **Iwaihime** es propiedad de Ryukishi07 / DMM GAMES / Entergram.
