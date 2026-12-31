@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo ==========================================================
echo   Desinstalador del parche al español para Iwaihime (Steam)
echo ==========================================================
echo.

set "GAME_DIR="
for %%D in (
    "C:\Program Files (x86)\Steam\steamapps\common\Iwaihime"
    "C:\Program Files\Steam\steamapps\common\Iwaihime"
    "D:\SteamLibrary\steamapps\common\Iwaihime"
    "E:\SteamLibrary\steamapps\common\Iwaihime"
    "F:\SteamLibrary\steamapps\common\Iwaihime"
    "G:\SteamLibrary\steamapps\common\Iwaihime"
) do (
    if exist "%%~D\data\l\1.m.orig" (
        set "GAME_DIR=%%~D"
        goto :found
    )
)

echo No se detecto automaticamente la copia de seguridad (1.m.orig).
echo Arrastra aqui la carpeta principal del juego (donde esta iw.exe) y pulsa Enter:
set /p "GAME_DIR=> "
set "GAME_DIR=%GAME_DIR:"=%"

:found
if not exist "%GAME_DIR%\data\l\1.m.orig" (
    echo [ERROR] No se encontro "%GAME_DIR%\data\l\1.m.orig".
    echo Tambien puedes restaurar el juego desde Steam: Propiedades - Archivos instalados - Verificar integridad.
    pause
    exit /b 1
)

copy /Y "%GAME_DIR%\data\l\1.m.orig" "%GAME_DIR%\data\l\1.m" >nul
del /Q "%GAME_DIR%\data\l\1.m.orig" >nul

echo.
echo [LISTO] Se restauro el archivo original en ingles (1.m).
echo.
pause
