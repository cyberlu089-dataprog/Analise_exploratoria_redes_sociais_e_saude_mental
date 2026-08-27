import os
import kagglehub
import pandas as pd

# Download do dataset
path = kagglehub.dataset_download("uditjain13/social-media-screen-time-and-mental-health-2026")

# carregamento do arquivo 
arquivos = os.listdir(path)
arquivo_csv = [f for f in arquivos if f.endswith('.csv')][0]
caminho_completo = os.path.join(path, arquivo_csv)

df = pd.read_csv(caminho_completo)

# caminho de conversão do arquivo para Excel 
caminho_saida = r"C:\Users\luizp\OneDrive\Documentos\projetos\indice_de_saude_mental\dados_tempo_tela_saude_mental.xlsx"
df.to_excel(caminho_saida, index=False, sheet_name="Dados")

print(f"Arquivo salvo com sucesso em: {os.path.abspath(caminho_saida)}")