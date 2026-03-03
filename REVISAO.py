nome = input('Insira seu nome: ')
number = int(input('Insira o número: '))

if number > 2:
    contador = 0
    while contador < number:
        print('Olá,', nome)
        contador = contador + 1