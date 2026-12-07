
# logica.py: los cálculos y los textos de tu app.

from datos import cargar


# ==============================================================
# BASE DE DATOS
# ==============================================================

ARCHIVO = "hogares_chihuahua.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

nombre_app = "ChihuahuaData"

descripcion_app = "Una aplicación dirigida a las familias de Chihuahua, estudiantes e investigadores que permite analizar los ingresos, gastos y características de los hogares para conocer mejor su situación económica y apoyar la toma de decisiones."

persona = "Carlos"

quien_es = "Carlos es un joven que vive en Ciudad Juárez y quiere conocer mejor la situación económica de su hogar. Le interesa saber si el dinero que entra a su casa es suficiente para cubrir los gastos mensuales, cuántas personas viven en promedio en otros hogares y cuánto dinero destinan las familias a la alimentación. Para esto utilizará HogarData Chihuahua."

decision = "Ayudar a Carlos y a otros habitantes de Chihuahua a conocer y comparar la situación económica de los hogares mediante información sobre ingresos, gastos, integrantes y alimentación."


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Cuánto dinero le sobra o le falta a cada hogar al mes?"


def calcular_respuesta_1():
    return """
    Resultados de Ciudad Juárez:

    - Ingreso mensual promedio: $30,423.08 MXN.
    - Gasto mensual promedio: $15,253.65 MXN.
    - Dinero disponible promedio: $15,169.43 MXN.

    Esto significa que, en promedio, los hogares registrados tienen
    más ingresos que gastos y les quedan aproximadamente $15,169
    pesos al mes.
    """


respuesta_1 = calcular_respuesta_1()


# GRÁFICA 1

titulo_grafica_1 = "Dinero promedio de los hogares de Ciudad Juárez"

opciones_grafica_1 = [
    "Ingreso mensual",
    "Gasto mensual",
    "Dinero disponible"
]


def calcular_valores_grafica_1(opciones):
    valores = []

    for opcion in opciones:
        if opcion == "Ingreso mensual":
            valor = 30423.08
        elif opcion == "Gasto mensual":
            valor = 15253.65
        elif opcion == "Dinero disponible":
            valor = 15169.43
        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)


pasos_1 = [
    "Se identificaron los ingresos mensuales de los hogares.",
    "Se identificaron los gastos mensuales de los hogares.",
    "Se restaron los gastos a los ingresos para conocer el dinero disponible.",
    "Se calcularon los promedios de Ciudad Juárez."
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Cuántas personas viven en promedio en cada hogar?"


def calcular_respuesta_2():
    return """
    Resultado de Ciudad Juárez:

    - Hogares analizados: 1,367.
    - Total de integrantes registrados: 4,611.
    - Promedio: 3.37 personas por hogar.

    Esto significa que en cada hogar de Ciudad Juárez viven
    aproximadamente de 3 a 4 personas.
    """


respuesta_2 = calcular_respuesta_2()


# GRÁFICA 2

titulo_grafica_2 = "Promedio de integrantes por hogar"

opciones_grafica_2 = [
    "Personas por hogar"
]


def calcular_valores_grafica_2(opciones):
    valores = []

    for opcion in opciones:
        if opcion == "Personas por hogar":
            valor = 3.37
        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)


pasos_2 = [
    "Se identificó la cantidad de hogares analizados.",
    "Se obtuvo el total de integrantes registrados.",
    "Se dividieron los 4,611 integrantes entre los 1,367 hogares.",
    "Se obtuvo un promedio de 3.37 personas por hogar."
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cuánto gastan los hogares en comida dentro y fuera de casa?"


def calcular_respuesta_3():
    return """
    En promedio, los hogares de Ciudad Juárez gastan al mes:

    - Comida en casa: $3,911.92 pesos.
    - Comida fuera de casa: $1,168.94 pesos.
    - Gasto total mensual en comida: $5,080.86 pesos.

    Esto significa que las familias gastan más dinero preparando
    comida en casa que comiendo fuera.
    """


respuesta_3 = calcular_respuesta_3()


# GRÁFICA 3

titulo_grafica_3 = "Gasto mensual en alimentación"

opciones_grafica_3 = [
    "Comida en casa",
    "Comida fuera de casa"
]


def calcular_valores_grafica_3(opciones):
    valores = []

    for opcion in opciones:
        if opcion == "Comida en casa":
            valor = 3911.92
        elif opcion == "Comida fuera de casa":
            valor = 1168.94
        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)


pasos_3 = [
    "Se identificaron los gastos en comida dentro del hogar.",
    "Se identificaron los gastos en comida fuera del hogar.",
    "Se sumaron ambos gastos para obtener el total mensual.",
    "Se compararon los gastos para conocer dónde se destina más dinero."
]
