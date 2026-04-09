exelente = 0
bom = 0
ruim = 0
entrevistas = 50

print("inicio da pesquisa de satistisfação do cliente")

for i in range(entrevistas):
    print(f"\nEntrevistado nº {i + 1}:")

    nome = input("digite seu nome:")
    Idade = int(input("digite sua idade:"))
    print("digite sua opinião: 1 - exelente 2 - bom 3- ruim")
    opiniao = int(input("sua resporsta:"))

    if opiniao == 1:
        exelente += 1
    elif opiniao == 2:
        bom += 1
    elif opiniao == 3:
        ruim += 1
    else:
        print("opção inválida, por favor digite 1, 2 ou 3")

print("total de opiniões:")
print(f"total de entrevistados: {entrevistas}")
print(f"exelente: {exelente}")
print(f"bom: {bom}")
print(f"ruim: {ruim}")
