s = "engenharia de dados"
contagem = {}

for caractere in s:
    if caractere in contagem:
        contagem[caractere] += 1
    else:
        contagem[caractere] = 1

print(contagem)