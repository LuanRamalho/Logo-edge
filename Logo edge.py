import requests
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

def exibir_logo_edge(url):
    """
    Baixa o logo do Edge a partir de uma URL e o exibe usando Matplotlib.

    Args:
        url (str): O link direto para a imagem do logo.
    """
    print(f"Buscando imagem em: {url}")
    
    try:
        # 1. Requisição HTTP para obter a imagem
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Lança um erro para status de erro (4xx ou 5xx)

        # 2. Abrir a imagem com Pillow (PIL)
        # BytesIO simula um arquivo na memória com os dados binários da imagem
        image_data = BytesIO(response.content)
        img = Image.open(image_data)
        
        # 3. Converter a imagem da PIL para um array do Matplotlib
        # Matplotlib usa arrays NumPy; o Pillow.Image.open() tem um método para isso
        img_array = plt.np.array(img)
        
        # 4. Exibir a imagem usando Matplotlib
        plt.figure(figsize=(6, 6)) # Define o tamanho da janela
        
        # Exibe o array de imagem
        plt.imshow(img_array) 
        
        # Remove os eixos e ticks para focar na imagem pura
        plt.axis('off') 
        
        plt.title("Logo do Microsoft Edge")
        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar a imagem: {e}")
    except FileNotFoundError:
        print("Erro: A imagem não pôde ser aberta. Verifique se o link está correto e se o conteúdo é uma imagem.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

# ⚠️ Nota: Use um link direto para um logo PNG/JPG válido. 
# Links de ícones oficiais podem mudar, mas este é um exemplo de um link de ícone público.
EDGE_LOGO_URL = "https://www.hardware.com.br/wp-content/uploads/static/wp/2019/11/04/microsoft.jpg"

# Executa a função
exibir_logo_edge(EDGE_LOGO_URL)