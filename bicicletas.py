from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcion3 import calcular_promedio_notas
from funcioncuatro import evaluar_bicicleta



#paso 1 creo el equipo:
equipoUno=crear_lista_estudiantes(4)


#paso 2 evaluar los componentes de eficiencia, estabilidad, parecido de la bicicleta 

notasEficiencia=crear_lista_notas(50)
notasEstabilidad=crear_lista_notas(50)
notasParecido=crear_lista_notas(50)

#paso 3 calcular la nota promedio de cada componente
eficiencia=calcular_promedio_notas(notasEficiencia)
estabilidad=calcular_promedio_notas(notasEstabilidad)
parecido=calcular_promedio_notas(notasParecido)

#evaluo la bicicleta

evaluacionFinal=evaluar_bicicleta(eficiencia,estabilidad,parecido)

#paso 5 muestro el resultado 

print(f"el resultado del equipo 1 fue:{evaluacionFinal}")


