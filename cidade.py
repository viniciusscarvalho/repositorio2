# Construa um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "Rio"
cid = str(input('Em que cidade você nasceu? ')).strip()
print(cid[0:5].upper() == 'RIO')

