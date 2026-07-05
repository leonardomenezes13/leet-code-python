#espaco vai ser um array
#figurinha vai ser um espaco nesse array
#lista de figurinhas ja compradas
#1a linha contem um INTEIRO N que indica numero total de figurinhas e espacos nesse album
#2a linha contem um INTEIRO M indicando o numero de figurinhas JA compradas.
#QUANTAS FIGURINHAS FALTAAM P COMPLETAR UM ALBUM?

N = int(input("Digite o número total de figurinhas: "))
M = int(input("Digite o número de figurinhas q vc comprou:"))

figurinhas = set()

for i in range(M):
    x = int(input("Digite as figurinhas q vieram: "))

    figurinhas.add(x)
    figurinhas.add(x)
    figurinhas.add(x)

faltam = N - len(figurinhas)
print("------")
print(faltam)



