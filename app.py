
import streamlit as st

# Ejecutar desde Thonny
if not st.runtime.exists():
    import sys
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__,
                "--server.runOnSave", "true",
                "--server.showEmailPrompt", "false"]
    sys.exit(cli.main())

import logica

st.set_page_config(
    page_title=logica.nombre_app,
    page_icon="📊",
    layout="wide"
)

# ==============================================================
# DISEÑO OSCURO
# ==============================================================

st.markdown("""
<style>

/* Fondo principal */
.stApp {
    background: #080E1B;
    color: #F8FAFC;
}

/* Barra lateral */
[data-testid="stSidebar"] {
    background-color: #0D1729;
    border-right: 1px solid #1E293B;
}

/* Textos */
h1, h2, h3, h4, p, label {
    color: #F8FAFC;
}

/* Título principal */
h1 {
    font-weight: 750;
}

/* Contenedores */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #111C30;
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 12px;
}

/* Métricas */
[data-testid="stMetric"] {
    background-color: #111C30;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263650;
}

/* Navegación */
[data-testid="stSidebarNav"] {
    background-color: #0D1729;
}

/* Botones */
.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
    border: none;
}

/* Separadores */
hr {
    border-color: #263650;
}

/* Texto secundario */
[data-testid="stCaptionContainer"] {
    color: #94A3B8;
}

/* Gráficas y tablas */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: #111C30;
    border-radius: 12px;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #111C30;
    border: 1px solid #263650;
    border-radius: 12px;
}

/* Navegación seleccionada */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #1D3150;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==============================================================
# FUNCIONES
# ==============================================================

def grafica(titulo, opciones, valores,
            nombre_opciones, nombre_valores):

    if len(opciones) == 0:
        return

    st.subheader("📊 " + titulo)

    if len(opciones) != len(valores):
        st.warning(
            f"La gráfica no se puede dibujar: "
            f"{nombre_opciones} y {nombre_valores} "
            "deben tener la misma cantidad de elementos."
        )
        return

    etiquetas = []

    for opcion in opciones:
        etiquetas.append(str(opcion))

    st.bar_chart(
        {"Opción": etiquetas, "Valor": valores},
        x="Opción",
        y="Valor",
        sort=False,
        color="#3B82F6"
    )


def pasos(lista):

    st.subheader("🧮 Cómo se calculó")

    for numero, paso in enumerate(lista, start=1):
        st.markdown(
            f"""
            <div style="
                background:#111C30;
                border:1px solid #263650;
                border-radius:10px;
                padding:12px;
                margin-bottom:8px;
                color:#E2E8F0;">
                <span style="color:#60A5FA;">
                **Paso {numero}**
                </span>
                <br>
                {paso}
            </div>
            """,
            unsafe_allow_html=True
        )


def pagina_de_pregunta(numero, pregunta, respuesta,
                       titulo, opciones, valores, lista_de_pasos):

    st.caption(f"PREGUNTA {numero}")

    st.title(pregunta)

    with st.container(border=True):
        st.caption("RESULTADO")
        st.markdown(respuesta)

    grafica(
        titulo,
        opciones,
        valores,
        "opciones_grafica_" + str(numero),
        "valores_grafica_" + str(numero)
    )

    st.divider()

    pasos(lista_de_pasos)


# ==============================================================
# PÁGINA DE INICIO
# ==============================================================

def inicio():

    st.title("📊 " + logica.nombre_app)

    st.markdown(
        f"<p style='color:#94A3B8;font-size:18px;'>"
        f"{logica.descripcion_app}</p>",
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Bienvenido a ChihuahuaData")

    st.write(
        "Explora los datos económicos de los hogares "
        "de Ciudad Juárez y conoce sus principales características."
    )

    columna_1, columna_2, columna_3 = st.columns(3)

    with columna_1:
        st.markdown("### 💰 Ingresos y gastos")
        st.write("Conoce cuánto dinero reciben y gastan los hogares.")

    with columna_2:
        st.markdown("### 👨‍👩‍👧 Integrantes")
        st.write("Descubre cuántas personas viven en cada hogar.")

    with columna_3:
        st.markdown("### 🍽️ Alimentación")
        st.write("Analiza cuánto dinero se destina a la comida.")

    st.divider()

    st.subheader("Resumen de resultados")

    st.markdown("#### Ingresos y gastos")
    st.markdown(logica.respuesta_1)

    st.markdown("#### Integrantes por hogar")
    st.markdown(logica.respuesta_2)

    st.markdown("#### Alimentación")
    st.markdown(logica.respuesta_3)

    st.divider()

    st.caption(
        f"Base de datos: {len(logica.filas):,} hogares registrados."
    )

    with st.expander("Ver una fila de la base de datos"):
        st.write(logica.filas[0])


# ==============================================================
# PREGUNTAS
# ==============================================================

def pregunta_1():

    pagina_de_pregunta(
        1,
        logica.pregunta_1,
        logica.respuesta_1,
        logica.titulo_grafica_1,
        logica.opciones_grafica_1,
        logica.valores_grafica_1,
        logica.pasos_1
    )


def pregunta_2():

    pagina_de_pregunta(
        2,
        logica.pregunta_2,
        logica.respuesta_2,
        logica.titulo_grafica_2,
        logica.opciones_grafica_2,
        logica.valores_grafica_2,
        logica.pasos_2
    )


def pregunta_3():

    pagina_de_pregunta(
        3,
        logica.pregunta_3,
        logica.respuesta_3,
        logica.titulo_grafica_3,
        logica.opciones_grafica_3,
        logica.valores_grafica_3,
        logica.pasos_3
    )


# ==============================================================
# NAVEGACIÓN
# ==============================================================

pagina = st.navigation([
    st.Page(inicio, title="Inicio", default=True, icon="🏠"),
    st.Page(pregunta_1, title="Pregunta 1", icon="💰"),
    st.Page(pregunta_2, title="Pregunta 2", icon="👥"),
    st.Page(pregunta_3, title="Pregunta 3", icon="🍽️"),
])


# ==============================================================
# BARRA LATERAL
# ==============================================================

with st.sidebar:

    st.title("📊 ChihuahuaData")

    st.caption("ANÁLISIS DE HOGARES")

    st.divider()

    st.caption("ESTA APP ES PARA")

    st.markdown(f"### {logica.persona}")

    st.write(logica.quien_es)

    st.divider()

    st.caption("SU DECISIÓN")

    st.write(logica.decision)

    st.divider()

    st.caption("Datos de Chihuahua")

    st.markdown(
        f"**{len(logica.filas):,}** registros disponibles"
    )


pagina.run()

