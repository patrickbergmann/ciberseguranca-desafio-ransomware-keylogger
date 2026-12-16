import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet

# Lista os arquivos de uma pasta, mantendo as excessões
def list_files():
    exceptionsFiles = ["encrypt.py","mykey.key","decrypt.py","LEIA-ME.txt"] 
    files =[]
    for file in os.listdir():
        if os.path.isfile(file) and file not in exceptionsFiles:
            files.append(file)
    return files

# Carrega a chave gerada no encrypt, caso não exista, não é possivel continuar
def load_key():
    keyPath = Path('./mykey.key')
    try:
        if keyPath.exists():
            with open(keyPath, "rb") as key:
                return key.read()        
    except FileNotFoundError:
            print(f"Chave {keyPath} não existe!")
            sys.exit(1)

# Executa a descriptografia,
# Uma senha correta deve ser informada para continuar
# Remove o sufixo .locked do arquivo, devolvendo sua extensão original
def file_descrypt(key, files):
    passphrase = "crypto"
    upassword = input("Insira a senha para descriptografar os arquivos:")
    if upassword == passphrase:
        for file in files:
            pathFile = Path(file)
            if pathFile.is_file() and pathFile.name.endswith('.locked'):
                with open(file, "rb") as thefile:
                    content = thefile.read()
                    content_decrypt = Fernet(key).decrypt(content)
                with open(file, "wb") as thefile:
                    thefile.write(content_decrypt)
                oldNameFile = pathFile.with_name(pathFile.name.removesuffix('.locked'))
                pathFile.rename(oldNameFile)
            print("Arquivo recuperado: ", file, "->", oldNameFile)
    else:
        print("Senha incorreta!")
        sys.exit(1)            

# Executa
def main():
    files = list_files()
    key = load_key()
    file_descrypt(key, files)
    print("Arquivos restaurados!")

if __name__=="__main__":
    main()