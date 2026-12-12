# I. Selección múltiple — 20 puntos
# Seleccionen una alternativa por pregunta.
# 1. ¿Qué imprime el saludo?
# *
# Mensaje inicial
nombre = "Alex"
print("Hola", nombre)
# HolaAlex
# nombre
# Hola Alex
# No imprime nada
# 2. ¿Cuál es la función de pass?
# *
if 8 > 3:
    pass
# Dejar un bloque válido sin ejecutar ninguna acción
# Finalizar Python
# Mostrar False
# Repetir una instrucción
# 3. ¿Qué línea inicia una condición válida para comprobar que edad es igual a 18?
# *
# if edad = 18:
# if edad == 18
# if edad != 18:
# if edad == 18:
# 4. ¿Qué tipos tienen a, b, c, d y e, en ese orden?
# *
a = 8
b = 2.5
c = "8"
d = True
e = complex(3)
# int, int, str, bool, float
# int, float, str, bool, complex
# str, float, int, bool, int
# int, float, str, str, int
# 5. ¿Qué afirmación es correcta?
# *
import random
n = random.randint(5, 10)
dia = random.choice(["lunes", "viernes"])
# n nunca puede ser 10
# n puede ser 5 o 10; dia será uno de los dos textos
# dia será siempre lunes
# n es necesariamente decimal
# 6. ¿Qué valores imprime el siguiente ejemplo introductorio?
# *
for n in range(1, 4):
    print(n)
1, 2, 3, 4
0, 1, 2
4
1, 2, 3
# 7. ¿Cómo almacenar una nota decimal ingresada por teclado?
# *
nota = float(input("Nota: "))
nota = int(input("Nota: "))
nota = input("Nota: ")
nota = str(input("Nota: "))
# 8. ¿Qué imprime la conversión de tipos?
# *
# print(int(7.9), float(3), type("5"))
# 8 3 <class 'int'>
# 7.9 3.0 <class 'str'>
# 7 3.0 <class 'str'>
# 7 3 <class 'int'>
# 9. Con nombre = "Sol" y edad = 16, ¿qué grupo contiene tres maneras válidas de imprimir exactamente Hola Sol 16?
# *
# print("Hola " + nombre + edad); print(nombre); print(edad)
# print("Hola {nombre} {edad}"); print(nombre, edad); print(edad)
# print("Hola", nombre); print("Hola", edad); print("Hola")
# print(f"Hola {nombre} {edad}"); print("Hola {} {}".format(nombre, edad)); print("Hola %s %d" % (nombre, edad))
# 10. ¿Qué resultado se obtiene?
# *
texto = "PYTHON web"
print(texto.lower().replace("web", "3").upper())
# python 3
# PYTHON WEB
# PYTHON 3
# python web
# 11. ¿Qué imprime este código?
# *
palabra = "banana"
print(palabra.count("a"), palabra.find("na"), palabra[0])
# 2 3 b
# 3 2 b
# 3 3 a
# 3 -1 b
# 12. ¿Qué secuencia de valores se imprime?
# *
print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())
# True True True False True
# True False True False True
# False True True False True
# True True False True False
# 13. ¿Cómo queda la lista?
# *
datos = [4, 8, 12]
datos[1] = 10
datos.append(20)
datos.pop(0)
# [4, 10, 12]
# [8, 12, 20]
# [10, 12, 20]
# [10, 12]
# 14. ¿Qué expresión accede al número 9?
# *
matriz = [[2, 4, 6], [7, 8, 9]]
# matriz[2][3]
# matriz[0][2]
# matriz[1][1]
# matriz[1][2]
# 15. ¿Qué imprime el código?
# *
a = [1, 2] * 2 + [3]
print(a[1:4])
# [2, 1, 2]
# [1, 2, 1]
# [2, 1, 2, 3]
# [1, 2, 3]
# 16. ¿Cuál instrucción permite obtener (2, 4, 6) a partir de t = (2, 4)?
# *
# t[2] = 6
# t = t + (6,)
# t.append(6)
# t = t + (6)
# 17. ¿Qué imprime la consulta de datos personales?
# *
p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))
# True Sin curso 2
# False Sin curso 2
# True None 3
# True curso 2
# 18. ¿Qué método permite obtener pares de clave y valor?
# *
# .keys()
# .values()
# .items()
# .clear()
# 19. ¿Qué imprime el programa después de copiar el diccionario?
# *
a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])
# 1 1
# 0 2
# 0 1
# 1 2
# 20. ¿Qué expresión es verdadera cuando edad = 18 y inscrito = False?
# *
# edad < 18 and inscrito
# edad > 18 or inscrito
# edad != 18
# edad >= 18 and not inscrito

# II. Interpretación de código — 16 puntos
# Analicen el código y seleccionen el resultado. Los datos de entrada se indican cuando corresponda.
# 21. Si se ingresan 3.0 y 5.0, ¿qué imprime el programa al final?
# *
a = float(input("Primera nota: "))
b = float(input("Segunda nota: "))
promedio = (a + b) / 2
if promedio >= 6:
    print("Sobresaliente")
elif promedio >= 4:
    print(f"Aprobado: {promedio}")
else:
    print("Reprobado")
# Reprobado
# Aprobado: 4.0
# Sobresaliente
# Aprobado: 8.0
# 22. ¿Cuál es la última línea que se imprime?
# *
archivo = "Informe FINAL.PY".lower()
partes = archivo.split(" ")
nombre = "_".join(partes)
if nombre.endswith(".py"):
    print(nombre)
else:
    print("Inválido")
# informe_final.py
# informe final.py
# Informe_FINAL.PY
# Inválido
# 23. ¿Qué imprime la lista invertida?
# *
nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()
if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")
# Ana
# Luis
# Eva
# 2
# 24. ¿Qué imprime la comparación de secuencias?
# *
t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)
if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")
# 9 3 (9, 3)
# 3 9 [9, 3]
# Error
# 3 9 (9, 3)
# 25. ¿Qué imprime el validador de código?
# *
codigo = "AB12"
if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")
# Válido
# Revisar
# Inválido
# False
# 26. ¿Qué imprime la consulta de cursos?
# *
usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]
if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")
# Python
# Sin acceso
# u1
# Web
# 27. ¿Qué imprime la consulta de stock?
# *
stock = {"a": 2, "b": 4, "c": 1}
x = stock.pop("b")
del stock["c"]
if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)
# 0
# 1
# 2
# 4
# 28. ¿Qué imprime el programa, en orden?
# *
n = 25
if n > 10:
    print("A")
if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")
# A
# B
# A, B
# A, B, C

# III. Detectar y corregir errores — 15 puntos
# Para cada ejercicio escriban: 1) error, 2) código completo corregido y 3) explicación breve.
# 29. Corrijan la sintaxis de la condición.
# *
edad = 18
if edad >= 18:
    print("Mayor de edad")
else:
    edad = 18
    print("Menor de edad")
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
# 30. Corrijan la comparación del código de acceso.
# *
codigo = "PY2026"
if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")
codigo = "PY2026"
if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")
# 31. Corrijan el programa para aceptar una nota decimal.
# *
nota = input("Nota: ")
if nota >= 4.0:
    print("Aprobado")
else:
    print("Reprobado")

# Supongan que se ingresa un número válido entre 1 y 7. No se exige validar texto.
nota = float(input("Nota: "))
if nota >= 4.0:
    print("Aprobado")
else:
    print("Reprobado")
# 32. Corrijan la actualización sin convertir la tupla en lista.
# *
niveles = ("básico", "medio")
niveles[1] = "avanzado"
if niveles[1] == "avanzado":
    print(niveles)
niveles = ["básico", "medio"]
niveles[1] = "avanzado"
if niveles[1] == "avanzado":
    print(niveles)
# 33. Corrijan el mensaje sin eliminar el número de la salida.
# *
cantidad = 3
if cantidad > 0:
    print("Productos: " + cantidad)
else:
    print("Sin productos")
cantidad = 3
if cantidad > 0:
    print("Cantidad de Productos: ", cantidad)
else:
    print("Sin productos")


# IV. Completar código — 16 puntos
# Completen únicamente los cuatro espacios marcados con ___ en cada programa. Cada espacio equivale a 1 punto. Peguen el código completo, sin modificar las demás instrucciones y respetando la indentación. Se aceptan soluciones equivalentes.
# 34. Completen un cálculo de promedio de dos notas.
# *
a = float(input("Nota 1: "))
b = float(input("Nota 2: "))

notas = []
notas.append(a)
notas.append(b)

prom = (notas[0] + notas[1]) / len(notas)

if prom >= 4:
    print("Aprobado")
else:
    print("Reprobado")

# Supongan entradas numéricas válidas. El promedio debe ser al menos 4.0 para aprobar.

# 35. Completen el validador de archivos.
# *
archivo = input("Archivo: ").lower()
if archivo.endswith(".py") and len(archivo) > 3:
    print("Archivo Python")
else:
    print("Archivo inválido")

# Debe aceptar extensiones .PY y .py, pero no un nombre vacío antes de la extensión.

# 36. Completen la consulta de productos disponibles; si existe, muestren su índice, de lo contrario indiquen que no está disponible.
# *
tienda = {"productos": ["pan", "leche", "arroz"]}
p = input("Producto: ").lower()
productos = tienda["productos"]
if p in productos:
    pos = productos.index(p)
    print(f"Posición: {pos}")
else:
    print("No disponible")


# 37. Completen la actualización de stock.
# *
stock = {"pan": 5, "leche": 3}
p = input("Producto: ").lower()
c = input("Cantidad a agregar: ")
if p in stock and c.isdigit():
    cantidad = int(c)
    actual = stock.get(p)
    stock.update({p: actual + cantidad})
    print(stock[p])
else:
    print("Dato inválido")

# Supongan entradas con caracteres ASCII. Se permite agregar cero unidades.

# V. Desafíos prácticos integradores — 33 puntos
# Desarrollen, ejecuten y prueben cada programa en Python. Peguen el código completo. No necesitan ciclos ni funciones propias.

# 38. Desafío 1 — Sistema de clasificación académica
# *
# Soliciten el nombre y tres notas decimales. Guarden las notas en una lista. 
# Si alguna está fuera de 1.0 a 7.0 inclusive, informen que los datos no son válidos y no calculen resultados. 
# Si son válidas, calculen el promedio, la nota mayor y la menor. 
# Clasifiquen el promedio sin redondearlo previamente: sobresaliente desde 6.0; 
# aprobado desde 4.0 hasta menos de 6.0; reprobado por debajo de 4.0. Muestren nombre, 
# promedio con dos decimales, mayor, menor y clasificación con f-strings.
nombre = input("Ingrese nombre: ")
nota1 = float(input("Ingrese nota 1: "))
nota2 = float(input("Ingrese nota 2: "))
nota3 = float(input("Ingrese nota 3: "))
notas = [nota1, nota2, nota3]

if 1.0 <= nota1 <= 7.0 and 1.0 <= nota2 <= 7.0 and 1.0 <= nota3 <= 7.0:
    promedio = sum(notas) / len(notas)
    notaMayor = max(notas)
    notaMenor = min(notas)
    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"
    print(f"""Nombre: {nombre}
    Promedio: {promedio}
    Nota mayor: {notaMayor}
    Nota menor: {notaMenor}
    Clasificación: {clasificacion}""")
else:
    print("Los datos no son válidos")




# 39. Desafío 2 — Sistema de compra y descuentos
# *
# Creen el catálogo {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000} en pesos chilenos. 
# Soliciten nombre del cliente, producto y cantidad. Usen lower() para normalizar el producto y 
# al menos otro método de strings para el nombre o la cantidad. Verifiquen que el producto exista y 
# que la cantidad sea un entero positivo. Supongan que se ingresan cantidades en formato entero 
# (pueden ser negativas). Si los datos son válidos calculen subtotal y descuento: 
# desde $30.000, 15%; desde $15.000 y menos de $30.000, 10%; por debajo de $15.000, 0%. 
# Muestren cliente, producto, cantidad, subtotal, descuento en pesos y total. 
# Si hay un error, informen el motivo y no calculen la venta.
catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}
cliente = input("Nombre de cliente: ")
producto = input("Producto: ").lower()
cantidad = input("Cantidad: ")

if producto != "cuaderno" and producto != "lapiz" and producto != "mochila":
    print(f"""Error
    El producto no existe en el catálogo""")
elif cantidad.isdigit() == False:
    print(f"""Error
    La cantidad debe ser un número positivo""")
elif int(cantidad) == 0:
    print(f"""Error
    La cantidad no puede ser cero""")
else:
    cantidad = int(cantidad)
    precio = catalogo[producto]
    subtotal = precio * cantidad
    if subtotal >= 30000:
        descuento = subtotal * 0.15
    elif subtotal >= 15000:
        descuento = subtotal * 0.10
    else:
        descuento = 0
    total = subtotal - descuento
    print(f"""Cliente: {cliente}
    Producto: {producto}
    Cantidad: {cantidad}
    Subtotal: {subtotal}
    Descuento: {descuento}
    Total: {total}""")




# 40. Desafío 3 — Acceso a evento tecnológico
# *
# Soliciten nombre ficticio, edad entera, categoría, inscripción (si/no, sin tilde) y código. 
# Normalicen categoría e inscripción con lower(). Almacenen los datos en un diccionario y 
# definan una tupla con las categorías permitidas: estudiante y expositor. 
# Supongan que el código contiene únicamente caracteres ASCII. 
# El código debe tener exactamente seis caracteres alfanuméricos, 
# e iniciar con dos letras "LV" mayúsculas (pueden usar slicing). 
# El acceso requiere edad entre 15 y 99 inclusive, categoría permitida, inscripción "si" y código válido. 
# Si hay varios problemas, informen el primero según este orden: 
# edad, categoría, inscripción ("no" o valor distinto de "si"), código. 
# Si todo se cumple muestren acceso autorizado y el nombre. Utilicen if/elif/else y operadores lógicos.
nombre = input("Nombre ficticio: ")
edad = int(input("Edad ficticia: "))
categoria = input("Categoria: ").lower()
inscripcion = input("Inscripcion (si/no): ").lower()
codigo = input("Codigo: ")
datos = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}
categorias = ("estudiante", "expositor")

if datos["edad"] < 15:
    print("Edad no requerida")
elif datos["edad"] > 99:
    print("Edad no requerida")
elif datos["categoria"] != categorias[0] and datos["categoria"] != categorias[1]:
    print("Categoría no permitida")
elif datos["inscripcion"] != "si":
    print("Inscripción no válida")
elif len(datos["codigo"]) != 6:
    print("Código válido")
elif datos["codigo"][0:2] != "LV":
    print("Código válido")
elif datos["codigo"].isalnum() == False:
    print("Código válido")
else:
    print(f"""Acceso autorizado
    {datos["nombre"]}""")
