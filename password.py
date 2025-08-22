# Senha correta definida
senha_correta = "1234"

# Número máximo de tentativas
tentativas_max = 3

for tentativa in range(1, tentativas_max + 1):
    senha_usuario = input("Digite a senha de 4 dígitos: ")

    if senha_usuario == senha_correta:
        print("Acesso permitido!")
        break  # Sai do loop porque acertou
    else:
        if tentativa < tentativas_max:
            print(f"Senha incorreta! Você tem mais {tentativas_max - tentativa} tentativas.")
        else:
            print("Acesso bloqueado!")
