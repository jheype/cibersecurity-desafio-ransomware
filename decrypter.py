import os
import pyaes # type: ignore

def decrypt_file(file_name, key):
    try:
        with open(file_name, "rb") as file:
            file_data = file.read()

        aes = pyaes.AESModeOfOperationCTR(key)
        decrypt_data = aes.decrypt(file_data)

        os.remove(file_name)

        original_file_name = file_name.replace(".ransomwaretroll", "")
        with open(original_file_name, "wb") as new_file:
            new_file.write(decrypt_data)
        
        print(f"Arquivo {file_name} descriptografado com sucesso para {original_file_name}")
    except FileNotFoundError:
        print(f"Erro: O arquivo {file_name} não foi encontrado.")

if __name__ == "__main__":
    KEY = b"testeransomwares"
    decrypt_file("teste.txt.ransomwaretroll", KEY)