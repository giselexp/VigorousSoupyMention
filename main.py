#Exercício 01
# votos = [0] * 6
# print("As opções são: \n 1=windows serv \n 2=unix \n 3=linux \n 4=netware \n 5=mac OS \n 6=outros \n 0=sair")

# while True:
#     voto = int(input("Informe o voto (1-6) ou
0 para encerrar: "))

#     if voto == 0:
#         break
#     elif 1 <= voto <= 6:
#         votos[voto - 1] += 1
#     else:
#         print("Voto inválido!")

# sistemas = [
#     "Windows Server",
#     "Unix",
#     "Linux",
#     "Netware",
#     "Mac OS",
#     "Outro"
# ]

# total = sum(votos)

# print("\nSistema Operacional     Votos   %")
# print("-----------------------------------")

# for i in range(6):
#     percentual = (votos[i] / total) * 100 if total > 0 else 0
#     print(f"{sistemas[i]:20} {votos[i]:5} {percentual:.0f}%")

# print("-----------------------------------")
# print(f"Total                  {total}")

# if total > 0:
#     maior = max(votos)
#     indice = votos.index(maior)

#     print(
#         f"\nO Sistema Operacional mais votado foi o "
#         f"{sistemas[indice]}, com {maior} votos, "
#         f"correspondendo a {(maior / total) * 100:.0f}% dos votos."
#     )
# else:
#     print("\nNenhum voto foi registrado.")

  #Exercício 02
# salarios = []
# abonos = []

# while True:
#       salario = float(input("Salário: "))

#       if salario == 0:
#           break

#       abono = salario * 0.20

#       if abono < 100:
#           abono = 100

#       salarios.append(salario)
#       abonos.append(abono)

# print("\nSalário        - Abono")

# for i in range(len(salarios)):
#       print(f"R$ {salarios[i]:8.2f} - R$ {abonos[i]:8.2f}")

# print(f"\nForam processados {len(salarios)} colaboradores")
# print(f"Total gasto com abonos: R$ {sum(abonos):.2f}")
# print(f"Valor mínimo pago a {abonos.count(100)} colaboradores")

# if abonos:
#       print(f"Maior valor de abono pago: R$ {max(abonos):.2f}")
# else:
#  print("Nenhum colaborador foi processado.")

   #Exercício 03
# nomes = []
# consumos = []

# for i in range(5):
#     print(f"\nVeículo {i + 1}")
#     nomes.append(input("Nome: "))
#     consumos.append(float(input("Km por litro: ")))
# print("\nRelatório Final")

# mais_economico = 0

# for i in range(5):
#     litros = 1000 / consumos[i]
#     custo = litros * 2.25
#     print(f"{i + 1} - {nomes[i]:<10} - {consumos[i]:.1f} - {litros:.1f} litros - R$ {custo:.2f}")

#Exercício 04

defeitos = [0, 0, 0, 0]

while True:
    codigo = int(input("Informe o defeito (1-4) ou 0 para encerrar: "))

    if 1 <= codigo <= 4:
        defeitos[codigo - 1] += 1
    elif codigo == 0:
        break
    else:
        print("Código inválido!")

total = sum(defeitos)

print("\nQuantidade de mouses testados:", total)
print("\nSituação\t\t\t\tQuantidade\tPercentual")

descricoes = [
"necessita da esfera",
"necessita de limpeza",
"necessita troca do cabo ou conector",
"quebrado ou inutilizado"
]
for i in range(4):
     percentual = (defeitos[i] / total) * 100 if total > 0 else 0
     print(f"{i + 1}- {descricoes[i]:<30} {defeitos[i]:<10} {percentual:.0f}%")
     print(f"Total de defeitos: {total}")
