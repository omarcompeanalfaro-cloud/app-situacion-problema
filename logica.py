
# logica.py: los cálculos y los textos de tu app.

from datos import cargar


# ==============================================================
# BASE DE DATOS
# ==============================================================

ARCHIVO = "hogares_chihuahua.csv"

filas = cargar(ARCHIVO)

municipio_objetivo = "Juárez"

# Filtramos únicamente los hogares de Ciudad Juárez.
hogares_juarez = []

for fila in filas:
    if fila["municipio"] == municipio_objetivo:
        hogares_juarez.append(fila)


# Función para calcular el promedio de cualquier columna.
def calcular_promedio(registros, columna):
    suma = 0
    cantidad = 0

    for fila in registros:
        valor = fila[columna]

        if valor is not None:
            suma += valor
            cantidad += 1

    if cantidad > 0:
        return suma / cantidad

    return 0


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

    ingreso_promedio = calcular_promedio(
        hogares_juarez, "ingreso_mensual"
    )

    gasto_promedio = calcular_promedio(
        hogares_juarez, "gasto_mensual"
    )

    disponible_promedio = ingreso_promedio - gasto_promedio

    return f"""
    Resultados de Ciudad Juárez:

    - Ingreso mensual promedio: ${ingreso_promedio:,.2f} MXN.
    - Gasto mensual promedio: ${gasto_promedio:,.2f} MXN.
    - Dinero disponible promedio: ${disponible_promedio:,.2f} MXN.

    Esto significa que, en promedio, los hogares registrados tienen
    más ingresos que gastos y les quedan aproximadamente
    ${disponible_promedio:,.2f} pesos al mes.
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

    ingreso = calcular_promedio(
        hogares_juarez, "ingreso_mensual"
    )

    gasto = calcular_promedio(
        hogares_juarez, "gasto_mensual"
    )

    disponible = ingreso - gasto

    valores = []

    for opcion in opciones:

        if opcion == "Ingreso mensual":
            valor = ingreso

        elif opcion == "Gasto mensual":
            valor = gasto

        elif opcion == "Dinero disponible":
            valor = disponible

        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_1 = calcular_valores_grafica_1(
    opciones_grafica_1
)


pasos_1 = [
    "Se identificaron los ingresos mensuales de los hogares de Ciudad Juárez.",
    "Se identificaron los gastos mensuales de los hogares.",
    "Se calcularon los promedios de ingresos y gastos utilizando los datos del CSV.",
    "Se restó el gasto promedio al ingreso promedio para conocer el dinero disponible."
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Cuántas personas viven en promedio en cada hogar?"


def calcular_respuesta_2():

    total_hogares = len(hogares_juarez)

    total_integrantes = 0

    for fila in hogares_juarez:
        if fila["integrantes"] is not None:
            total_integrantes += fila["integrantes"]

    if total_hogares > 0:
        promedio_integrantes = total_integrantes / total_hogares
    else:
        promedio_integrantes = 0

    return f"""
    Resultado de Ciudad Juárez:

    - Hogares analizados: {total_hogares:,}.
    - Total de integrantes registrados: {total_integrantes:,}.
    - Promedio: {promedio_integrantes:.2f} personas por hogar.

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

    promedio_integrantes = calcular_promedio(
        hogares_juarez, "integrantes"
    )

    valores = []

    for opcion in opciones:

        if opcion == "Personas por hogar":
            valor = promedio_integrantes
        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_2 = calcular_valores_grafica_2(
    opciones_grafica_2
)


pasos_2 = [
    "Se filtraron los hogares correspondientes a Ciudad Juárez.",
    "Se recorrieron los registros para sumar sus integrantes.",
    "Se contó la cantidad de hogares analizados.",
    "Se dividió el total de integrantes entre el número de hogares para obtener el promedio."
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cuánto gastan los hogares en comida dentro y fuera de casa?"


def calcular_respuesta_3():

    comida_casa = calcular_promedio(
        hogares_juarez, "gasto_comida_casa"
    )

    comida_fuera = calcular_promedio(
        hogares_juarez, "gasto_comida_fuera"
    )

    gasto_total = comida_casa + comida_fuera

    return f"""
    En promedio, los hogares de Ciudad Juárez gastan al mes:

    - Comida en casa: ${comida_casa:,.2f} pesos.
    - Comida fuera de casa: ${comida_fuera:,.2f} pesos.
    - Gasto total mensual en comida: ${gasto_total:,.2f} pesos.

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

    comida_casa = calcular_promedio(
        hogares_juarez, "gasto_comida_casa"
    )

    comida_fuera = calcular_promedio(
        hogares_juarez, "gasto_comida_fuera"
    )

    valores = []

    for opcion in opciones:

        if opcion == "Comida en casa":
            valor = comida_casa

        elif opcion == "Comida fuera de casa":
            valor = comida_fuera

        else:
            valor = 0

        valores.append(valor)

    return valores


valores_grafica_3 = calcular_valores_grafica_3(
    opciones_grafica_3
)


pasos_3 = [
    "Se identificaron los gastos en comida dentro del hogar.",
    "Se identificaron los gastos en comida fuera del hogar.",
    "Se calcularon los promedios de ambos gastos utilizando los datos del CSV.",
    "Se sumaron los promedios y se compararon para conocer dónde se destina más dinero."
]
