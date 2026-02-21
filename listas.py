#necesito crear una lista de 500 notas (1,5)
# MOCK es un dato simulado 
import random 
notas=[]
for i in range(5): 
    nota=random.randint(1,5)
    #aprender a llenar una lista
    notas.append(nota)

#manipulando listas con phyton 
notas.insert(1,80) #insertar un valor en una posicion especifica
notas.remove(80)# eliminar un valor especifico de la lista
notas.pop(0)# eliminar el primer elemento de la lista
notas.sort(reverse=True) #ordenar la lista de mayor a menor
notas.clear() #eliminar todos los elementos de la lista
print(notas)
