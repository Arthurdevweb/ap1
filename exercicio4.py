conteudo_exemplo = "Arthur recebeu cinco votos"

with open("votos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(conteudo_exemplo)

print("Arquivo 'votos.txt' criado com sucesso!")


palavra_alvo = input("Digite a palavra a ser buscada: ").lower()

with open("votos.txt", "r") as arquivo:
    
    conteudo = arquivo.read().lower()
    
    palavras = conteudo.split()
    
    total = palavras.count(palavra_alvo)

print("A palavra '%s' foi encontrada %d vezes." % (palavra_alvo, total))