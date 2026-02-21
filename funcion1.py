def crear_lista_estudiantes(numeroEstudiantes):
   estudiantes=[]
   for _ in range(numeroEstudiantes):
      estudiante={}
      estudiante["id"]=input("Digita tu ID: ")
      estudiante["nombre"]=input("Digita tu nombre: ")
      estudiante["documento"]=input("Digita tu documento: ")
      estudiante["Semestre"]=input("Digita tu semestre: ")
      estudiantes.append(estudiante)
   return estudiantes

crear_lista_estudiantes(5)

#la lista va primero que el diccionario porque el diccionario es un elemento de la lista