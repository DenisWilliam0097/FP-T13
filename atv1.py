num = -1

while num < 0:
    num = int(input("Digite um número positivo: "))
    if num < 0:
      print("Invalido. Digite um número positivo")
print(f"Seu número é: {num}")