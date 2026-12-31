@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo ========================================================
echo   Instalador del parche al español para Iwaihime (Steam)
echo ========================================================
echo.

set "PATCH_FILE=%~dp0patch\1.m"
if not exist "%PATCH_FILE%" (
    echo [ERROR] No se encontro "%PATCH_FILE%".
    echo Asegurate de descomprimir todos los archivos del repositorio antes de ejecutar este instalador.
    pause
    exit /b 1
)

set "GAME_DIR="
for %%D in (
    "C:\Program Files (x86)\Steam\steamapps\common\Iwaihime"
    "C:\Program Files\Steam\steamapps\common\Iwaihime"
    "D:\SteamLibrary\steamapps\common\Iwaihime"
    "E:\SteamLibrary\steamapps\common\Iwaihime"
    "F:\SteamLibrary\steamapps\common\Iwaihime"
    "G:\SteamLibrary\steamapps\common\Iwaihime"
) do (
    if exist "%%~D\data\l\1.m" (
        set "GAME_DIR=%%~D"
        goto :found
    )
)

echo No se detecto automaticamente la carpeta de Iwaihime.
echo Arrastra aqui la carpeta principal del juego (donde esta iw.exe) y pulsa Enter:
set /p "GAME_DIR=> "
set "GAME_DIR=%GAME_DIR:"=%"

:found
if not exist "%GAME_DIR%\data\l\1.m" (
    echo.
    echo [ERROR] No se encontro "%GAME_DIR%\data\l\1.m".
    echo Verifica que la ruta sea la carpeta correcta de Iwaihime en Steam.
    pause
    exit /b 1
)

echo Juego detectado en: "%GAME_DIR%"

if not exist "%GAME_DIR%\data\l\1.m.orig" (
    echo Creando copia de seguridad en data\l\1.m.orig ...
    copy /Y "%GAME_DIR%\data\l\1.m" "%GAME_DIR%\data\l\1.m.orig" >nul
) else (
    echo Ya existe una copia de seguridad en data\l\1.m.orig (se conserva intacta).
)

echo Aplicando parche en español...
copy /Y "%PATCH_FILE%" "%GAME_DIR%\data\l\1.m" >nul
if errorlevel 1 (
    echo [ERROR] No se pudo copiar el archivo. Cierra el juego o ejecuta como administrador.
    pause
    exit /b 1
)

echo.
echo [LISTO] Parche instalado correctamente.
echo Abre Iwaihime en Steam y selecciona el idioma "English" para jugar en español.
echo.
pause
