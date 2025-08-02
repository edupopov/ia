import os
import csv

# Caminho da área de trabalho do usuário
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_dir = os.path.join(desktop_path, "scrapByEdu")

# Garante que a pasta existe
os.makedirs(output_dir, exist_ok=True)

# Caminho do arquivo CSV
csv_path = os.path.join(output_dir, "books.csv")

# Cabeçalhos do CSV
headers = ["title", "price", "rating", "availability", "category", "image_url"]

# Cria o arquivo CSV com cabeçalhos
with open(csv_path, mode='w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(headers)

print(f"Arquivo vazio criado com sucesso em: {csv_path}")
