# Exemplo de dicionário Python.


# A lista de pares é cercada por chaves, enquanto os pares são separados por vírgulas, e as chaves e os valores por dois pontos.


dictionary = {"gato": "chat", "cachorro": "chien", "cavalo": "cheval"}   # Chaves e valores.
phone_numbers = {'chefe': 5551234567, 'Suzy': 22657854310}  # Chaves e valores (telefone).
empty_dictionary = {}
 
print(dictionary)
print(phone_numbers)
print(empty_dictionary)
 
# {'gato': 'chat', 'cachorro': 'chien', 'cavalo': 'cheval'}
#{'chefe': 5551234567, 'Suzy': 22657854310}
# {}

# Se quiser obter qualquer um dos valores, é necessário fornecer um valor-chave válido.

print(dictionary['gato'])
print(phone_numbers['Suzy'])


print("gato" not in dictionary)   # Para saber se tal chave pertence ao dicionário.
print('cavalo' in dictionary)
print('passaro' in dictionary)



# Exemplo 1:
dictionary = {
              "gato": "chat",
              "cachorro": "chien",
              "cavalo": "cheval"
}
# Exemplo 2:
phone_numbers = {'chefe': 5551234567,
              'Suzy': 22657854310
}


# Modificação e adição de valores

dictionary = {"gato": "chat", "cachorro": "chien", "cavalo": "cheval"}
 
dictionary['gato'] = 'minou'
print(dictionary)
 
# {'gato': 'minou', 'cachorro': 'chien', 'cavalo': 'cheval'}


# Adição de uma nova chave 

dictionary = {"gato": "chat", "cachorro": "chien", "cavalo": "cheval"}
 
dictionary['swan'] = 'cygne'
print(dictionary)
 
# {'gato': 'chat', 'cachorro': 'chien', 'cavalo': 'cheval', 'swan': 'cygne'}


# Um outro método é usar o update()

dictionary = {"gato": "chat", "cachorro": "chien", "cavalo": "cheval"}
 
dictionary.update({"pato": "canard"})
print(dictionary)
 

# Removendo uma chave

del dictionary['cachorro']


# Remover o último item de um dicionário

dictionary.popitem()
print(dictionary) # saídas: {'gato: 'chat', 'cachorro': 'chien'}
