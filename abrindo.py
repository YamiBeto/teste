# with open("arquivo.txt","w") as file:
#     file.write("Olá, mundo!")

# with open("arquivo.txt","r+") as file:
#     conteudo = file.read()
#     file.write("\Adicional mais conteudo")

# with open("arquivo.txt","a") as file:
#     file.write("\nLinha final")

# with open("arquivo.txt","w") as file:
#     file.write("Linha 1\n")
#     file.write("Linha 2\n")
#     file.write("Linha 3\n")

with open('arquivo.txt', 'r') as file:
    # Lê todo o conteúdo do arquivo
    conteudo = file.read()
    print(conteudo)

# Abre o arquivo no modo de leitura ('r')
with open('arquivo.txt', 'r') as file:
    # Lê a primeira linha do arquivo
    linha1 = file.readline()
    # Lê a segunda linha do arquivo
    linha2 = file.readline()
    # Lê a terceira linha do arquivo
    linha3 = file.readline()

print(linha1)
print(linha2)
print(linha3)