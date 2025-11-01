from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os
import glob
from dotenv import load_dotenv

load_dotenv()

OLLAMA_API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/generate")
API_KEY = os.getenv("API_KEY", "dF-8D8za_O61gLAP_IYOyM0imtWzExIaagg2M9hpBtw")

app = Flask(__name__)
CORS(app)

print(f"Configuração: OLLAMA_API_URL={OLLAMA_API_URL}")
print(f"Configuração: API_KEY={API_KEY[:5]}...{API_KEY[-5:] if API_KEY else ''}")

def carregar_informacoes_ong():
    """
    Carrega todas as informações da ONG dos arquivos de texto na pasta data/
    """
    informacoes = ""
    data_dir = "data"
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        return "Pasta de dados criada. Adicione arquivos com informações da ONG na pasta data/"
    
    for pasta in ["sobre_ong", "faq"]:
        pasta_path = os.path.join(data_dir, pasta)
        if os.path.exists(pasta_path):
            for arquivo in os.listdir(pasta_path):
                if arquivo.endswith(".txt"):
                    try:
                        with open(os.path.join(pasta_path, arquivo), 'r', encoding='utf-8') as f:
                            nome_arquivo = os.path.splitext(arquivo)[0].replace('_', ' ').title()
                            informacoes += f"--- {nome_arquivo} ---\n"
                            informacoes += f.read() + "\n\n"
                    except Exception as e:
                        print(f"Erro ao ler arquivo {arquivo}: {e}")
    
    ia_context_path = os.path.join(data_dir, "ia_context_prompt.txt")
    ia_context = ""
    if os.path.exists(ia_context_path):
        try:
            with open(ia_context_path, 'r', encoding='utf-8') as f:
                ia_context = f.read()
        except Exception as e:
            print(f"Erro ao ler arquivo de contexto da IA: {e}")

    return ia_context, informacoes if informacoes else "ℹ️ Nenhuma informação específica da ONG encontrada nos arquivos de dados."

@app.route('/')
def serve_frontend():
    print("Servindo frontend")
    return send_from_directory('.', 'chat.html')

@app.route('/api/info')
def ver_informacoes():
    informacoes = carregar_informacoes_ong()
    return jsonify({"informacoes": informacoes})

@app.route("/api/chat", methods=["POST"])
def chat():
    print("Recebida requisição para /api/chat")
    
    if API_KEY and API_KEY != "disable":
        api_key = request.headers.get("x-api-key")
        print(f"API Key recebida: {api_key}")
        if api_key != API_KEY:
            print("API Key inválida")
            return jsonify({"error": "unauthorized"}), 401

    data = request.get_json()
    print(f"Dados recebidos: {data}")
    
    if not data or "messages" not in data:
        print("Payload inválido")
        return jsonify({"error": "invalid payload"}), 400

    ia_context, informacoes_ong = carregar_informacoes_ong()
    print(f"Contexto da IA carregado: {len(ia_context)} caracteres")
    print(f"Informações da ONG carregadas: {len(informacoes_ong)} caracteres")

    messages = data["messages"]
    prompt_text = f"""{ia_context}

INFORMAÇÕES SOBRE A ONG NOVO HORIZONTE:
{informacoes_ong}

"""
    
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        if role == "user":
            prompt_text += f"Usuário: {content}\n"
        else:
            prompt_text += f"Assistente: {content}\n"
    prompt_text += "Assistente:"

    print(f"Prompt enviado para Ollama: {prompt_text[:200]}...")

    try:

        print(f"Enviando para Ollama: {OLLAMA_API_URL}")
        response = requests.post(OLLAMA_API_URL, json={
            "model": "mistral:latest",
            "prompt": prompt_text,
            "stream": False
        })

        response.raise_for_status()
        ollama_response = response.json()
        answer = ollama_response.get("response", "").strip()
        
        print(f"Resposta recebida: {answer[:100]}...")

        return jsonify({"response": answer})

    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com Ollama: {str(e)}")
        return jsonify({"error": "failed to reach ollama", "detail": str(e)}), 500

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model": "mistral:latest"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)