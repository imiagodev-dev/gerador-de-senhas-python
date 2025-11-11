import random
import string

def gerar_senha(tamanho, usar_simbolos):
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = "!@#$%&*"

    todos = letras + numeros
    if usar_simbolos:
        todos += simbolos

    senha = [
        random.choice(letras),
        random.choice(numeros)
    ]
    if usar_simbolos:
        senha.append(random.choice(simbolos))

    senha += random.choices(todos, k=tamanho - len(senha))
    random.shuffle(senha)
    return ''.join(senha)


print("=== GERADOR DE SENHAS PERSONALIZADO ")
tamanho = int(input("Tamanho da senha: "))
simbolos_opcao = input("Quer incluir símbolos especiais? (s/n): ").lower() == 's'

senha = gerar_senha(tamanho, simbolos_opcao)
print(f"\nSua senha é: {senha}")
