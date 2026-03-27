dictionary = {"gato":"chat", "dog":"chien", "cavalo": "cheval"}
for chave in dictionary.keys():
    print(chave, '->', dictionary[chave])

print("="*50)
for chave, valor in dictionary.items():
    print(chave, "->", valor)

print("="*50)
dictionary['gato'] = 'gato mia'
print(dictionary)

print("="*50)
for chave in sorted(dictionary.keys()):
    print(chave, "->", dictionary[chave])

print("="*50)
for valor in dictionary.values():
    print(valor)

print("="*50)
dictionary['ave'] = "galo"
for chave, valor in dictionary.items():
    print(chave, "->", valor)

print("="*50)
del dictionary['dog']
for chave, valor in dictionary.items():
    print(chave, "->", valor)

print("="*50)

dictionary['cachorro'] = "pinscher"
for chave, valor in dictionary.items():
    print(chave, "->", valor)


print("="*50)
dictionary.popitem()
for chave, valor in dictionary.items():
    print(chave, "->", valor)




