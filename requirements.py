requirements_content = """
requests
beautifulsoup4
pandas
flask
flask_sqlalchemy
flask_jwt_extended
flasgger
gunicorn
python-dotenv
"""

with open('/mnt/data/requirements.txt', 'w', encoding='utf-8') as f:
    f.write(requirements_content.strip())
