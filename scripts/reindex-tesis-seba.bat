@echo off
echo === Reindexacion forzada de tesis_seba ===
echo.

cd /d "C:\programas\proyectos\tesis_seba"

echo [1/4] Cerrando procesos que bloquean la DB...
taskkill /F /IM opencode-cli.exe 2>nul
taskkill /F /IM node.exe 2>nul
timeout /t 3 /nobreak >nul

echo [2/4] Verificando que rag_db_tmp no exista...
if exist ".opencode\rag_db_tmp" (
    echo    Limpiando rag_db_tmp residual...
    rmdir /s /q ".opencode\rag_db_tmp"
)

echo [3/4] Ejecutando reindexado con --force...
echo y | opencode-rag index --force
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: El reindexado fallo con codigo %ERRORLEVEL%.
    echo Revisa .opencode\opencode-rag.log para mas detalles.
    pause
    exit /b %ERRORLEVEL%
)

echo [4/4] Verificando resultado...
opencode-rag status | findstr /i "Indexed chunks\|Manifest status\|Orphan"

echo.
echo === Proceso completado ===
pause
