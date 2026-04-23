numero = None

while numero is None:
    try:
        numero = int(input("Digite um numero inteiro: "))
    except ValueError:
        print("Erro! Voce deve digitar um numero inteiro. Tente novamente seu boçal.")

print(f"Numero digitado: {numero}")