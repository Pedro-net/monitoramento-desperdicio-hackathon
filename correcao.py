import os

# Caminho da sua pasta de labels
pasta_labels = r'C:\Users\Pedroga\Desktop\IA_HACKATHON\train\labels'

for nome_arquivo in os.listdir(pasta_labels):
    if "_jpg.rf" in nome_arquivo:
        # Troca o _jpg por .jpg para bater com a imagem
        novo_nome = nome_arquivo.replace("_jpg.rf", ".jpg.rf")
        
        antigo = os.path.join(pasta_labels, nome_arquivo)
        novo = os.path.join(pasta_labels, novo_nome)
        
        os.rename(antigo, novo)
        print(f"Corrigido: {novo_nome}")

print("\nFeito! Agora os nomes dos .txt e .jpg são irmãos gêmeos.")