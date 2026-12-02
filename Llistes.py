Llista=[2,5,"hola"]
print(Llista[0])
print(Llista[2])


for s in range(len(Llista)):
    print("Posició", s,"Contingut:", Llista[s])

Llista.append(10) #afegim un element al final de la llista
print(Llista)
Llista.insert(1,30) #afegim element a la posició 1
print(Llista)
del Llista [1] #eliminem un element de la llista
print(Llista)
