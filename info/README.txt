1. Criar e Ativar o Ambiente Virtual (venv)

É altamente recomendado usar um ambiente virtual para isolar as dependências:

# Criar o ambiente virtual
python3 -m venv venv

# Ativar o ambiente virtual
source venv/bin/activate


2. Instalar as Dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias listadas no "requirements.txt":

pip install -r requirements.txt


3. INICIAR O SERVIDOR

Com o ambiente virtual ativado e as dependências instaladas, inicie o servidor Flask:

./start.sh

(Se o comando acima nã ofuncionar, tente "python3 app_isolated.py")


4. PARAR O SERVIDOR

Para parar o servidor, volte ao terminal onde ele está rodando e pressione "Ctrl + C".
