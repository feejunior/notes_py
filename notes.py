note_1 = float(input('Digite sua primeira nota: '))
note_2 = float(input('Digite sua segunda nota: '))
media = (note_1 + note_2) / 2
print(f'Sua média foi: {media}')

if media >= 5.9:
    print('Aprovado XD')
elif media >= 5.5:
    print('Aprovado mas com Distinção ^^')
else:
    print('Reprovado! ):')