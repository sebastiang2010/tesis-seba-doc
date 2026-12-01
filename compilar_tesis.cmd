@echo off
setlocal
pushd "%~dp0" || exit /b 1
call :compilar "%~1"
set "resultado=%errorlevel%"
popd
exit /b %resultado%

:compilar
set "modo="
if /i "%~1"=="/vigilar" set "modo=-pvc -view=none"
if not "%~1"=="" if not defined modo (
  echo Uso: compilar_tesis.cmd [/vigilar]
  exit /b 2
)

rem MiKTeX puede estar instalado para el usuario que abre esta consola.
set "miktexbin=%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64"
if exist "%miktexbin%\xelatex.exe" set "PATH=%miktexbin%;%PATH%"
xelatex.exe --version >nul
if errorlevel 1 (
  echo No se pudo ejecutar XeLaTeX con esta cuenta. 1>&2
  exit /b 1
)
latexmk.exe -v >nul
if errorlevel 1 (
  echo No se pudo iniciar latexmk. Revise el mensaje anterior y la disponibilidad de Perl. 1>&2
  exit /b 1
)

rem BibTeX y las pasadas adicionales se ejecutan cuando latexmk las necesita.
latexmk.exe -norc -pdfxe -no-shell-escape -interaction=nonstopmode -file-line-error -halt-on-error -Werror %modo% main.tex
set "resultado=%errorlevel%"
if not "%resultado%"=="0" echo Compilacion incompleta. Revise la salida anterior y main.log. 1>&2
exit /b %resultado%
