# with open('meuarquivo.txt', 'w') as file:
#     vasco = input("qual o seu nome ")
#     file.write("Ola Mundo\n")
#     file.write("Este é um arquivo de texto\n")
#     file.write(f"Criado {vasco}\n")

# with open('meuarquivo.txt', 'r') as file:

#     conteudo = file.read()
    
#     countador  = file.read(len(countador))


#     print(countador)


# Crie um programa que receba o nome de um arquivo
# de texto como entrada e conte o número de palavras
# no arquivo.


# print("meuarquivo.txt")
# with open('meuarquivo.txt','r') as file:
#     conteudo = file.read()
#     palavras = conteudo.split()
#     numero_de_palavras = len(palavras)
#     print(f"O número de palavras no arquivo é: {numero_de_palavras}")


# Crie um programa que receba o nome de dois
# arquivos de texto como entrada e crie um terceiro
# arquivo que seja a concatenação dos dois arquivos
# de entrada.

arquivo1 = input("Digite o nome do primeiro arquivo: ")
arquivo2 = input("Digite o nome do segundo arquivo: ")
arquivo3 = input("Digite o nome do terceiro arquivo: ")

with open(arquivo1, 'r') as file1, open(arquivo2, 'r') as file2, open(arquivo3, 'w') as file3:
    conteudo1 = file1.read()
    conteudo2 = file2.read()
    file3.write(conteudo1)
    file3.write("\n")
    file3.write(conteudo2)
print(f"Os arquivos {arquivo1} e {arquivo2} foram concatenados em {arquivo3}.")


