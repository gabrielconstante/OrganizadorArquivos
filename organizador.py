import os, shutil

def organizar(pasta):
    for arquivo in os.listdir(pasta):
        caminho = os.path.join(pasta, arquivo)
        if os.path.isfile(caminho):
            extensao = arquivo.split('.')[-1]
            destino = os.path.join(pasta, extensao)
            os.makedirs(destino, exist_ok=True)
            shutil.move(caminho, os.path.join(destino, arquivo))

if __name__ == "__main__":
    organizar(".")
    print("Arquivos organizados!")