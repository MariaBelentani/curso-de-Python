my_tuple = (1, 10, 100)

t1 = my_tuple + (1000, 10000)   # Vai unir as tuplas
t2 = my_tuple * 3   # Vai multiplicar as tuplas, assim como listas

print(len(t2))   # Vai exibir a quantidade de elementos da tupla.
print(t1)
print(t2)
print(10 in my_tuple)
print(-10 not in my_tuple)


# 9
# (1, 10, 100, 1000, 10000)
# (1, 10, 100, 1, 10, 100, 1, 10, 100)
# True
# True


# Tuplas interagindo.

var = 123
 
t1 = (1, )
t2 = (2, )
t3 = (3, var)
 
t1, t2, t3 = t2, t3, t1   # Os valores armazenados nelas circulam.
 
print(t1, t2, t3)


# Use as mesmas convenções às quais está acostumado ao usar listas.


my_tuple = (1, 10, 100, 1000)

print(my_tuple[0])
print(my_tuple[-1])
print(my_tuple[1:])
print(my_tuple[:-2])

for elem in my_tuple:
 print(elem)


# 1
# 1000
# (10, 100, 1000)
# (1, 10)
# 1
# 10
# 100
# 1000


# Podem ser criadas por parênteses ou separadas apenas por vírgulas.

tuple_1 = (1, 2, 4, 8)
tuple_2 = 1., .5, .25, .125  # Cada elemento de tupla pode ser de um tipo diferente 
 
print(tuple_1)
print(tuple_2)
 

# (1, 2, 4, 8)
# (1.0, 0.5, 0.25, 0.125)



# Exemplo 1
tuple_1 = (1, 2, 3)
for elem in tuple_1:
    print(elem)
 
# Exemplo 2
tuple_2 = (1, 2, 3, 4)
print(5 in tuple_2)
print(5 not in tuple_2)
 
# Exemplo 3
tuple_3 = (1, 2, 3, 4)
print(len(tuple_3))
print(5 not in tuple_3)
# Exemplo 4
tuple_4 = tuple_1 + tuple_2
tuple_5 = tuple_3 * 2
 
print(tuple_4)
print(tuple_5)
 
