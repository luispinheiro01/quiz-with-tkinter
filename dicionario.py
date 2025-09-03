perguntas = []

respostas_corretas = {
    'Qual a capital do Brasil ?': 'Brasilia',
    'Quem escreveu Don Casmurgo': 'Machado de Assis',
    'Qual o maior planeta do sistema soalar ?': 'Júpter',
    'Qual a formula da agua ?': 'H2O',
    'Quem pintou Mona Lisa ?': 'Leonardo da Vinci'
}

vamos = input('Vamos fazer um questionário sobre perguntas aleatórias? (s/n): ')
if vamos.lower() == 's':
    print('\nVamos à primeira pergunta!\n')

    pergunta = {}
    acertos = 0

    pergunta['Qual a capital do Brasil ?'] = input('Nome da capital: ').lower().strip()
    pergunta['Quem escreveu Don Casmurgo'] = input('Nome do autor: ').lower().strip()
    pergunta['Qual o maior planeta do sistema soalar ?'] = input('Nome do planeta: ').lower().strip()
    pergunta['Qual a formula da agua ?'] = input('Fórmula da água (use letra maiúscula): ').lower().strip()
    pergunta['Quem pintou Mona Lisa ?'] = input('Nome do pintor: ').lower().strip()

    perguntas.append(pergunta)

    for pergunta_texto in respostas_corretas:
        resposta_usuario = pergunta[pergunta_texto].strip().lower()
        resposta_correta = respostas_corretas[pergunta_texto].strip().lower()

        if resposta_usuario == resposta_correta:
            acertos += 1

    if acertos == len(respostas_corretas):
        print('\nParabéns! Você acertou todas as perguntas!')
    else:
        print('\nVocê não acertou todas as perguntas.')

    print(f'Sua pontuação foi: {acertos} de {len(respostas_corretas)}.')
else:
    print('Tudo bem, até a próxima!')


