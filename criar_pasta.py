import os

# Caminho da área de trabalho do usuário (Windows)
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_dir = os.path.join(desktop_path, "scrapByEdu")

try:
    os.makedirs(output_dir, exist_ok=True)
    print(f"Pasta criada com sucesso em: {output_dir}")
except Exception as e:
    print(f"Erro ao criar a pasta: {e}")
