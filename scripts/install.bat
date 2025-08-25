
---

### 📄 `scripts/install.bat`

```batch
@echo off
:: scripts/install.bat
:: Instalador do WebContext Analyzer

echo.
echo ============================================================
echo  WebContext Analyzer - Instalação Automática
echo ============================================================
echo.

where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python não encontrado. Instale Python 3.8+ e adicione ao PATH.
    pause
    exit /b 1
)

echo ✅ Criando ambiente virtual...
python -m venv venv
if %errorlevel% neq 0 ( goto erro )

echo ✅ Instalando dependências...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if %errorlevel% neq 0 ( goto erro )

mkdir data\analyses data\sessions data\logs >nul 2>&1
echo ✅ Estrutura de pastas criada.

if not exist ".env" (
    copy ".env.example" ".env" >nul
    echo ✅ Arquivo .env criado. Edite com suas credenciais.
)

echo @echo off > start.bat
echo call venv\Scripts\activate.bat >> start.bat
echo python main.py >> start.bat
echo pause >> start.bat
echo ✅ Atalho 'start.bat' criado.

echo.
echo ============================================================
echo  ✅ Instalação concluída!
echo ============================================================
echo.
echo 1. Edite o arquivo '.env' com suas credenciais.
echo 2. Execute 'start.bat' para iniciar o sistema.
echo.
pause
exit /b 0

:erro
echo ❌ Falha na instalação.
pause