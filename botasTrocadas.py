#BOTAS TROCADAS
# QUAL EH O PROBLEMA: RECEBE VARIAS BOTAS COM TAMANHO  E LADO
# EX: 40 , D; 41 , E
# PARA SER VALIDO: BOTA DIREITA E ESQUERDA DO MSM TAMANHO
# QUANTOS PARES DE BOTAS PODEM SER FORMADOS

total = int(input("Digite o total de botas: "))

direita = {}
esquerda = {}

for i in range(total):
    tamanho, lado = input().split()
    tamanho = int(tamanho)

    if lado == "D":
        if tamanho in direita:
            direita[tamanho] += 1
        else:
            direita[tamanho] = 1
        
    else: 
        if tamanho in esquerda: 
            esquerda[tamanho] += 1
        else:
            esquerda[tamanho] = 1

print(direita)
print(esquerda)


