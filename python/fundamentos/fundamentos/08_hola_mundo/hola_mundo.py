# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo")



# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
print("Hola, ", nombre)

# b) Usando +
print("Hola, " + nombre)




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print("Hola, ", numero)


# b) Usando +
print("Hola, " + str(numero))
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
print("Me encanta comer {} e {}".format(comida1, comida2))

# b) Con f-string
print(f"Me encanta comer {comida1} y {comida2}")




# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
comidaFav = "comida hogareña"
print(f"""¡ME ENCANTA COMER {comida1.upper()} y {comida2.upper()}!
Aunque me gusta ma´s la {comidaFav.lower()}.""")

# Desafío extra:
# Crear una lista con las letras separadas de la palabra
# "Parangaricutirimicuaro".
# Crear 4 variables con palabras utilizando las letras de esta lista. (Utilizando posiciones). 
# Uniendolas en una frase final. 
# Ejemplo: "Acuario"
listaLetra = ["P", "a", "r", "a", "n", "g", "a", "r", "i", 
              "c", "u", "t", "i", "r", "i", "m", "i", "c", "u", "a", "r", "o"]
print(listaLetra)
palabra1 = listaLetra[0].upper() + listaLetra[1] + listaLetra[2] + listaLetra[3] + listaLetra[5] + listaLetra[10] + listaLetra[1]
print(palabra1)
palabra2 = listaLetra[9].upper() + listaLetra[10] + listaLetra[2] + listaLetra[3]
print(palabra2)
palabra3 = listaLetra[1].upper() + listaLetra[15] + listaLetra[1] + listaLetra[2]
print(palabra3)
palabra4 = listaLetra[11].upper() + listaLetra[14] + listaLetra[20] + listaLetra[21]
print(palabra4)