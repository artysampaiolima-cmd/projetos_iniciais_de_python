def get_coordenadas():
    first = 10
    second = 20
    return first, second
x, y = get_coordenadas()
print(x)

pessoas = ['Jessica', 'Roberto', 'Maria']
for pessoa in pessoas:
    print(pessoa)


categorias = ['carne', 'doce']
objetos = ['cordeiro', 'bala', 'frango']

for categoria in categorias:
    for objeto in objetos:
        print(objeto, categoria)



numeros = list(range(1, 11))
print(numeros)





linguagens = ['Python', 'Java', 'C#', 'JavaScript']
index = 0
for lingua in linguagens:
    print(f'Index: {index}, Linguagem: {lingua}')
    index += 1




linguagens = ['Python', 'Java', 'C#', 'JavaScript']
list(enumerate(linguagens))
print(list(enumerate(linguagens)))


linguagens = ['Python', 'Java', 'C#', 'JavaScript']
for index, lingua in enumerate(linguagens):
    print(f'Index: {index} and Linguagem: {lingua}')


developers = ['Jessica', 'Roberto', 'Maria']
ids = [1, 2, 3]
for developer, id in zip(developers, ids):
    print(f'name: {developer}')
    print(f'id: {id}')

even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)

numeros = [1, 2, 3, 4, 5]
result = [(num, 'even_numbers') if num % 2 == 0 else (num, 'odd_numbers') for num in numeros]
print(result)

palavras = [ 'Python', 'Java', 'C#', 'JavaScript' ]

def palavra_grandes(palavra):
    return len(palavra) > 4

palavras_grandes = [palavra for palavra in palavras if palavra_grandes(palavra)]
print(list(filter(palavra_grandes, palavras)))


celsius= [0, 10, 20, 40]

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
farenheit = list(map(celsius_to_fahrenheit, celsius))
print(farenheit)


developer = "jessica"
print(list(developer))

numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.extend(even_numbers)
print(numbers)


my_str = '  hello world  '

trimmed_my_str = my_str.strip()
print(trimmed_my_str)  # hello world

my_str = 'hello world'

replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world