# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
nome= input("Digite seu nome:")
nota1=int(input("Digite a primeira nota;"))
nota2= int(input("Digite a segunda nota:"))
nota3= int(input("Digite a teceira nota:"))
média= float(nota1+nota2+nota3)/3
if média>=7.0:
    print("Aprovado.")
elif média== 5.0 and 6.9:
    print("Recuperação.")
else:
    print("Reprovado.")