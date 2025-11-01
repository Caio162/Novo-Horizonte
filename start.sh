VENV_PATH="./venv"

echo "Verificando e ativando ambiente virtual..."
if [ -d "$VENV_PATH" ]; then
    source "$VENV_PATH/bin/activate"
    echo "Ambiente virtual ativado."
else
    echo "Ambiente virtual não encontrado em $VENV_PATH. Por favor, crie-o com 'python3 -m venv venv' e tente novamente."
    exit 1
fi

REQUIREMENTS_PATH="./info/requirements.txt"

echo "Instalando dependências..."
"$VENV_PATH/bin/pip" install -r "$REQUIREMENTS_PATH"

echo "Iniciando servidor..."
"$VENV_PATH/bin/python" app.py
