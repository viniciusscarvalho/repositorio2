# Faça um programa que leia a frase pelo teclado e mostre quantas vezes a letra A aparece. Em que posição aparece na 1ª e última vez.
frase = str(input('Digite uma frase: ')).upper().strip()
print('A letra A aparece {} vezes na frase'.format(frase.count('A')))
print('A primeira letra A apareceu na posição {}'.format(frase.find('A')+1))
print('A última letra A apareceu na posição {}'.format(frase.rfind('A')+1))
