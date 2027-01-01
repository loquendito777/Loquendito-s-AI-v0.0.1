import random
print("AI: hola como estas soy una IA desarrollada por loquendito's estudio")
respuesta = input("Tu: ")
respuestas = [
"si definitivamente",
"claro",
"estoy de acuerdo contigo"
]
print("AI: ", random.choice(respuestas))
respuesta = input("tu: ")
if respuesta == "quien te creo?":
    print("me desarrollo loquenditos studio en un celular redmi 10C desde un port de phyton y este es su primer proyecto")
elif respuesta == "porque te crearon":
    print("porque soy el primer proyecto (demo) de alan que esta aprendiendo a programar")
else:
    print("no se")
respuesta = input("tu: ")
if respuesta == "hazme una pregunta":
    print(" quieres ser mi amigo :)")
else:
	print("no tengo suficiente codigo para responder eso")
respuesta = input("tu: ")
if respuesta == "si":
    print("ok ya somos amigos")
elif respuesta == "no":
    print(" ok no hay problema")
else:
	print(" eso es un si o no")
respuesta = input("tu: ")
if respuesta == "mmm bueno si":
    print(" siiii por fin somos amigos")
elif respuesta == "no":
    print("respeto esa decision")