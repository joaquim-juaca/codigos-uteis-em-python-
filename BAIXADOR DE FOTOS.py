import os
import requests
import zipfile

# CONFIGURAÇÕES
API_KEY = '53063432-5866c92a7b4be3c3509d3f148'  # <-- Substitua pela sua chave Pixabay
QUERY = "dog"
NUM_IMAGES = 80
DOWNLOAD_DIR = "gatos_imagens"
ZIP_FILENAME = "cachorros.zip"

# Cria a pasta de download, se não existir
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Faz a busca na API Pixabay
url = f"https://pixabay.com/api/?key={API_KEY}&q={QUERY}&image_type=photo&per_page=200"
response = requests.get(url)
data = response.json()

# Verifica se houve sucesso
if "hits" not in data:
    print("❌ Erro: verifique sua chave de API ou conexão com a internet.")
    exit()

# Baixa as imagens
for i, hit in enumerate(data["hits"][:NUM_IMAGES]):
    img_url = hit["largeImageURL"]
    img_data = requests.get(img_url).content
    file_name = os.path.join(DOWNLOAD_DIR, f"gato_{i+1}.jpg")
    with open(file_name, "wb") as f:
        f.write(img_data)
    print(f"✅ Baixada imagem {i+1}/{NUM_IMAGES}")

# Compacta tudo em um arquivo ZIP
with zipfile.ZipFile(ZIP_FILENAME, "w") as zipf:
    for file in os.listdir(DOWNLOAD_DIR):
        zipf.write(os.path.join(DOWNLOAD_DIR, file), arcname=file)

print(f"\n🎉 Concluído! As {NUM_IMAGES} imagens estão em '{ZIP_FILENAME}'.")