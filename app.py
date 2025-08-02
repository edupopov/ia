#############################################################################################
# API RESTful para consulta de livros extraídos do books.toscrape.com
# Eduardo Popovici - MBA Machine Learning Engineering FIAP
#############################################################################################

from flask import Flask, jsonify, request
from flasgger import Swagger
import pandas as pd
import os

app = Flask(__name__)
swagger = Swagger(app)

# Caminho do arquivo CSV na área de trabalho
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_dir = os.path.join(desktop_path, "scrapByEdu")
csv_path = os.path.join(output_dir, "books.csv")

def load_books():
    return pd.read_csv(csv_path)

@app.route('/')
def index():
    return """
    <h2>API de Livros - Projeto MBA Machine Learning Engineering - FIAP</h2>
    <p>Bem-vindo!<br>
    Acesse <a href='/apidocs'>/apidocs</a> para documentação interativa (Swagger).</p>
    <p>
    <strong>Endpoints principais:</strong><br>
    - <code>/api/v1/health</code>: Verifica se a API e o arquivo books.csv estão acessíveis.<br>
    &nbsp;&nbsp;• Teste no navegador: <a href='http://127.0.0.1:5000/api/v1/health'>http://127.0.0.1:5000/api/v1/health</a><br>
    - <code>/api/v1/books</code>: Lista todos os livros.<br>
    - <code>/api/v1/books/&lt;id&gt;</code>: Consulta livro por índice/ID.<br>
    - <code>/api/v1/categories</code>: Lista de categorias únicas.<br>
    - <code>/api/v1/books/search?title=&amp;category=</code>: Busca livros por título e/ou categoria.
    </p>
    <p>
    <strong>Como testar os endpoints:</strong><br>
    • <strong>GET</strong>: Use o navegador ou ferramentas como Postman, Insomnia, ou comandos curl:<br>
    <code>curl http://127.0.0.1:5000/api/v1/books</code>
    <br>
    • <strong>POST/PUT/DELETE</strong>: (Quando disponíveis) use Postman ou curl com o método e corpo apropriado.<br>
    <small>No momento, apenas métodos GET estão implementados nesta API.</small>
    </p>
    """, 200

@app.route('/api/v1/health', methods=['GET'])
def health_check():
    """
    Verifica status da API e conectividade com os dados.
    ---
    responses:
      200:
        description: API online e CSV acessível
    """
    try:
        _ = load_books()
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        return jsonify({"status": "error", "details": str(e)}), 500

@app.route('/api/v1/books', methods=['GET'])
def get_books():
    """
    Lista todos os livros disponíveis.
    ---
    responses:
      200:
        description: Lista de livros
    """
    df = load_books()
    return jsonify(df.to_dict(orient="records"))

@app.route('/api/v1/books/<int:book_id>', methods=['GET'])
def get_book_by_id(book_id):
    """
    Retorna detalhes de um livro pelo ID (índice do CSV).
    ---
    parameters:
      - in: path
        name: book_id
        type: integer
        required: true
    responses:
      200:
        description: Detalhes do livro
      404:
        description: Livro não encontrado
    """
    df = load_books()
    if 0 <= book_id < len(df):
        return jsonify(df.iloc[book_id].to_dict())
    else:
        return jsonify({"error": "Livro não encontrado"}), 404

@app.route('/api/v1/categories', methods=['GET'])
def get_categories():
    """
    Lista todas as categorias disponíveis.
    ---
    responses:
      200:
        description: Lista de categorias
    """
    df = load_books()
    categories = sorted(df['category'].unique())
    return jsonify(categories)

@app.route('/api/v1/books/search', methods=['GET'])
def search_books():
    """
    Busca livros por título e/ou categoria.
    ---
    parameters:
      - in: query
        name: title
        type: string
      - in: query
        name: category
        type: string
    responses:
      200:
        description: Lista de livros filtrados
    """
    df = load_books()
    title = request.args.get('title', '').lower()
    category = request.args.get('category', '')
    if title:
        df = df[df['title'].str.lower().str.contains(title)]
    if category:
        df = df[df['category'].str.lower() == category.lower()]
    return jsonify(df.to_dict(orient="records"))

if __name__ == '__main__':
    app.run(debug=True)
