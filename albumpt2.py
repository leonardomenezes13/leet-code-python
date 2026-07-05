N = int(input("Digite a quantidade total de figurinhas: "))
M = int(input("Digite a quantidade de figurinhas que você comprou: "))

figurinhas = set()

for i in range(M):
    x = int(input())
    figurinhas.add(x)
    figurinhas.add(x)
    figurinhas.add(x)
    figurinhas.add(x)
    figurinhas.add(x)
    figurinhas.add(x)

faltam = N - len(figurinhas)

print(faltam)







