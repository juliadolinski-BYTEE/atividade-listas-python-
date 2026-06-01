turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5]
]

print("Média de cada aluno:")

for aluno in turma:
    media = sum(aluno[1:]) / 3
    print(aluno[0], "-", f"{media:.2f}")

maior_media = 0
melhor_aluno = ""

for aluno in turma:
    media = sum(aluno[1:]) / 3

    if media > maior_media:
        maior_media = media
        melhor_aluno = aluno[0]

print("\nAluno com maior média:")
print(melhor_aluno, "-", f"{maior_media:.2f}")

aprovados = []
reprovados = []

for aluno in turma:
    media = sum(aluno[1:]) / 3

    if media >= 6:
        aprovados.append(aluno[0])
    else:
        reprovados.append(aluno[0])

print("\nAprovados:")
print(aprovados)

print("\nReprovados:")
print(reprovados)

todas_notas = []

for aluno in turma:
    todas_notas.extend(aluno[1:])

media_geral = sum(todas_notas) / len(todas_notas)

print("\nMédia geral da turma:")
print(f"{media_geral:.2f}")

turma.append(['Felipe', 8.0, 7.5, 8.5])

ranking = sorted(
    turma,
    key=lambda aluno: sum(aluno[1:]) / 3,
    reverse=True
)

print("\nRanking da turma:")

for posicao, aluno in enumerate(ranking, start=1):
    media = sum(aluno[1:]) / 3
    print(f"{posicao}º - {aluno[0]} - Média {media:.2f}")