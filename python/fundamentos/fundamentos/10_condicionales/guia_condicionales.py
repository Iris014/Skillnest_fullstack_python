# Guía de Ejercicios: Lógica Fundamental

# I. Interacción y Condicionales (Básico)
# 1. Números Pares Dinámicos
# Desarrolla un programa que solicite al usuario cuántos números pares desea ver ($n$).
# El programa debe imprimir los primeros $n$ números pares positivos.
cantidad = int(input("Ingrese cuantos numeros pares desea ver: "))
numeros_par = 2

if cantidad >= 1:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 2:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 3:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 4:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 5:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 6:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 7:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 8:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 9:
    print(numeros_par)
    numeros_par += 2
if cantidad >= 10:
    print(numeros_par)
    numeros_par += 2

# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). 
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.
anio_nacimiento = int(input("Ingrese su anio de nacimiento: "))
anio_actual = 2026
edad_usuario = anio_actual - anio_nacimiento
mayoria_edad = 18
anios_faltantes = mayoria_edad - edad_usuario

if edad_usuario >= 18 and anios_faltantes <= 0:
    print(f"Usted tiene {edad_usuario} años de edad. Tiene la mayoria de edad.")
elif edad_usuario < 18 and anios_faltantes >= 1:
    print(f"Usted tiene {edad_usuario} años de edad. Le faltan {anios_faltantes} años para la mayoria de edad.")
else:
    print(f"Ingrese valores validos.")

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, 
# aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.
precio_producto = float(input("Ingrese precio de un producto: "))
cantidad_comprada = int(input("Ingrese cantidad comprada del producto: "))

subtotal = precio_producto * cantidad_comprada
descuento_aplicado = 0

if subtotal > 100:
    descuento_aplicado = subtotal * 0.15

total_final = subtotal - descuento_aplicado
print(f"""Subtotal: {subtotal}
      Descuento aplicado: {descuento_aplicado}
      Total final: {total_final}""")

# 4. Clasificador de Números
# Pide un número al usuario e indica si es: Positivo-Par, Positivo-Impar, Negativo-Par, 
# Negativo-Impar o Cero.
num = int(input("Ingrese un número: "))
if num == 0:
    print(f"El número es Cero")
elif num > 0 and num % 2 == 0:
    print(f"El número es Positivo-Par")
elif num > 0 and num % 2 != 0:
    print(f"El número es Positivo-Impar")
elif num < 0 and num % 2 == 0:
    print(f"El número es Negativo-Par")
else:
    print(f"El número es Negativo-Impar")


# II. Iteraciones y Bucles (Intermedio)
# 5. Tabla de Multiplicar Personalizada
# Solicita un número entero y muestra su tabla de multiplicar del 1 al 12, pero solo 
# muestra los resultados que sean múltiplos de 3.
entero = int(input("Ingrese un número entero para su tabla de multiplicar: "))
if (entero * 1) % 3 == 0: 
   print(f"{entero} x 1 = {entero * 1}")
if (entero * 2) % 3 == 0: 
   print(f"{entero} x 2 = {entero * 2}")
if (entero * 3) % 3 == 0: 
   print(f"{entero} x 3 = {entero * 3}")
if (entero * 4) % 3 == 0: 
   print(f"{entero} x 4 = {entero * 4}")
if (entero * 5) % 3 == 0: 
   print(f"{entero} x 5 = {entero * 5}")
if (entero * 6) % 3 == 0: 
   print(f"{entero} x 6 = {entero * 6}")
if (entero * 7) % 3 == 0: 
   print(f"{entero} x 7 = {entero * 7}")
if (entero * 8) % 3 == 0: 
   print(f"{entero} x 8 = {entero * 8}")
if (entero * 9) % 3 == 0: 
   print(f"{entero} x 9 = {entero * 9}")
if (entero * 10) % 3 == 0: 
   print(f"{entero} x 10 = {entero * 10}")
if (entero * 11) % 3 == 0: 
   print(f"{entero} x 11 = {entero * 11}")
if (entero * 12) % 3 == 0: 
   print(f"{entero} x 12 = {entero * 12}")

# 6. Sumatoria con Centinela
# Crea un programa que pida números continuamente y los sume. El ciclo debe terminar 
# cuando el usuario ingrese un número negativo. Al final, muestra la suma total (sin incluir el negativo).
suma = 0
num1 = float(input("Ingrese número 1: "))
if num1 >= 0:
    suma += num1
    num2 = float(input("Ingrese número 2: "))
    if num2 >= 0:
        suma += num2
        num3 = float(input("Ingrese número 3: "))
        if num3 >= 0:
            suma += num3
print(f"La suma total es {suma}")

# 7. Contador de Vocales
# Pide al usuario una frase o palabra. Utiliza un bucle para recorrer la cadena y contar cuántas vocales tiene en total.
frase = input("Ingrese una frase o palabra: ").lower()
len = len(frase)
lenSinVocales = frase.replace("a", "").replace("e", "").replace("i", "").replace("o", "").replace("u", "")
vocales = len - len(lenSinVocales)
print(f"La frase o palabra tiene {vocales} vocales en total")

# 8. Validación de Contraseña
# Define una contraseña en una variable. Pide al usuario que la intente adivinar. 
# Tienes un máximo de 3 intentos; si falla los 3, bloquea el acceso.
contrasena = "python123"
intento1 = input("Ingrese la contraseña: ")
if intento1 == contrasena:
    print(f"Contraseña válida")
else:
    print(f"Contraseña incorrecta. Intentos restantes 2")
    intento2 = input("Ingrese la contraseña: ")
    if intento2 == contrasena:
        print(f"Contraseña válida")
    else:
        print(f"Contraseña incorrecta. Intentos restantes 1")
        intento3 = input("Ingrese la contraseña: ")
        if intento3 == contrasena:
            print(f"Contraseña válida")
        else:
            print(f"Acceso bloqueado")


# III. Manejo de Arreglos / Listas (Avanzado)
# 9. Registro de Nombres
# Crea un arreglo vacío. Pide al usuario que ingrese 5 nombres. Guárdalos en el arreglo y, al final, 
# imprímelos en orden inverso al que fueron ingresados.
nombres = []
nombres.append(input("Ingrese el primer nombre: "))
nombres.append(input("Ingrese el segundo nombre: "))
nombres.append(input("Ingrese el tercer nombre: "))
nombres.append(input("Ingrese el cuarto nombre: "))
nombres.append(input("Ingrese el quinto nombre: "))
nombres.reverse()
print(f"Nombres en orden inverso: {nombres}")

# 10. Promedio de Notas
# Solicita al usuario cuántas notas desea ingresar. Almacena cada nota en un arreglo. 
# Al finalizar, calcula y muestra el promedio, la nota más alta y la más baja.
notas = []
notas.append(float(input("Ingrese la nota 1: ")))
notas.append(float(input("Ingrese la nota 2: ")))
notas.append(float(input("Ingrese la nota 3: ")))
promedio = sum(notas) / len(notas)
print(f"""El promedio de las notas es {promedio}
La nota más alta es {max(notas)}
La nota más baja es {min(notas)}""")

# 11. Filtro de Arreglos
# Dado un arreglo de números generado por el usuario, crea un nuevo arreglo que contenga 
# solo los números que sean mayores a 50. Muestra ambos arreglos.
arreglo = []
arreglo.append(float(input("Ingrese número 1: ")))
arreglo.append(float(input("Ingrese número 2: ")))
arreglo.append(float(input("Ingrese número 3: ")))
arregloNuevo = []
if arreglo[0] > 50: arregloNuevo.append(arreglo[0])
if arreglo[1] > 50: arregloNuevo.append(arreglo[1])
if arreglo[2] > 50: arregloNuevo.append(arreglo[2])
print(f"Números: {arreglo}")
print(f"Números mayores a 50: {arregloNuevo}")

# 12. Buscador de Elementos
# Crea una lista de 10 ciudades. Pide al usuario que ingrese el nombre de una ciudad y 
# el programa debe decir si la ciudad se encuentra en la lista y en qué índice (posición) está.
ciudades = ["santiago", "valparaiso", "concepcion", "arica", "iquique", "antofagasta", "la serena", "talca", "temuco", "punta arenas"]
busqueda = input("Ingrese el nombre de la ciudad a buscar: ").lower()
if busqueda == ciudades[0]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 0")
elif busqueda == ciudades[1]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 1")
elif busqueda == ciudades[2]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 2")
elif busqueda == ciudades[3]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 3")
elif busqueda == ciudades[4]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 4")
elif busqueda == ciudades[5]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 5")
elif busqueda == ciudades[6]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 6")
elif busqueda == ciudades[7]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 7")
elif busqueda == ciudades[8]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 8")
elif busqueda == ciudades[9]:
    print(f"La ciudad {busqueda} se encuentra en la lista en la posicion 9")
else:
    print(f"La ciudad {busqueda} no se encuentra en la lista")

# IV. Retos de Lógica Combinada
# 13. Simulación de Inventario
# Crea dos arreglos: uno para nombres_productos y otro para precios. Permite al usuario 
# ingresar 3 productos con sus precios. Luego, muestra una lista formateada: Producto: [Nombre] - Precio: $[Valor].
nombres_productos = []
precios = []
nombres_productos.append(input("Ingrese el nombre del producto 1: "))
precios.append(float(input("Ingrese el precio del producto 1: ")))
nombres_productos.append(input("Ingrese el nombre del producto 2: "))
precios.append(float(input("Ingrese el precio del producto 2: ")))
nombres_productos.append(input("Ingrese el nombre del producto 3: "))
precios.append(float(input("Ingrese el precio del producto 3: ")))
print(f"Producto: {nombres_productos[0]} - Precio: ${precios[0]}")
print(f"Producto: {nombres_productos[1]} - Precio: ${precios[1]}")
print(f"Producto: {nombres_productos[2]} - Precio: ${precios[2]}")

# 14. Generador de Lista de Compras
# Usa un bucle while para que el usuario agregue artículos a una lista de compras. 
# El proceso termina cuando el usuario escribe "terminar". Al final, muestra la lista ordenada alfabéticamente.
lista_compras = []
articulo1 = input("Agregue un articulo o escriba terminar: ")
if articulo1 != "terminar":
    lista_compras.append(articulo1)
    articulo2 = input("Agregue un articulo o escriba terminar: ")
    if articulo2 != "terminar":
        lista_compras.append(articulo2)
        articulo3 = input("Agregue un articulo o escriba terminar: ")
        if articulo3 != "terminar":
            lista_compras.append(articulo3)
lista_compras.sort()
print(f"Lista de compras ordenada: {lista_compras}")

# 15. Análisis de Temperaturas
# Solicita las temperaturas de los 7 días de la semana y guárdalas en un arreglo. Muestra:
# El promedio semanal.
# Cuántos días la temperatura fue superior a 25 grados.
# El día con la temperatura más baja (asumiendo que el índice 0 es Lunes).
dias_semana = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
temperaturas = []
temperaturas.append(float(input("Ingrese la temperatura del Lunes: ")))
temperaturas.append(float(input("Ingrese la temperatura del Martes: ")))
temperaturas.append(float(input("Ingrese la temperatura del Miercoles: ")))
temperaturas.append(float(input("Ingrese la temperatura del Jueves: ")))
temperaturas.append(float(input("Ingrese la temperatura del Viernes: ")))
temperaturas.append(float(input("Ingrese la temperatura del Sabado: ")))
temperaturas.append(float(input("Ingrese la temperatura del Domingo: ")))
promedioSemanal = sum(temperaturas) / len(temperaturas)

sobre25 = 0
if temperaturas[0] > 25: sobre25 += 1
if temperaturas[1] > 25: sobre25 += 1
if temperaturas[2] > 25: sobre25 += 1
if temperaturas[3] > 25: sobre25 += 1
if temperaturas[4] > 25: sobre25 += 1
if temperaturas[5] > 25: sobre25 += 1
if temperaturas[6] > 25: sobre25 += 1

minima = min(temperaturas)
indice = temperaturas.index(minima)
diaMasFrio = dias_semana[indice]

print(f"Promedio de temperatura semanal: {promedioSemanal}")
print(f"Dias con temperatura superior a 25 grados: {sobre25}")
print(f"El dia con la temperatura mas baja fue el {diaMasFrio} con {minima} grados")