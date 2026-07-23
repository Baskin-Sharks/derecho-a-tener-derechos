import streamlit as st

st.set_page_config(
    page_title="Derecho a tener derechos",
    page_icon="⚖️",
    layout="centered"
)

st.title("Derecho a tener derechos")

st.write(
    "Explora cómo distintos derechos se relacionan con situaciones "
    "de la vida cotidiana."
)

derecho = st.selectbox(
    "Escoge un derecho",
    [
        "Educación",
        "Salud",
        "Vivienda",
        "Trabajo",
        "Acceso a la información"
    ]
)

contenido = {
    "Educación": {
        "resumen": "Toda persona debe poder acceder a oportunidades educativas.",
        "pregunta": "¿Qué barreras pueden impedir el acceso a la educación?"
    },
    "Salud": {
        "resumen": "El acceso a servicios de salud adecuados influye en la dignidad y el bienestar.",
        "pregunta": "¿Todas las personas tienen el mismo acceso a servicios de salud?"
    },
    "Vivienda": {
        "resumen": "Una vivienda segura es parte de las condiciones necesarias para vivir dignamente.",
        "pregunta": "¿Qué ocurre cuando el costo de vivienda desplaza a una comunidad?"
    },
    "Trabajo": {
        "resumen": "El derecho al trabajo incluye condiciones justas, seguras y dignas.",
        "pregunta": "¿Cómo identificarías una condición laboral injusta?"
    },
    "Acceso a la información": {
        "resumen": "La información pública permite fiscalizar decisiones que afectan a la sociedad.",
        "pregunta": "¿Qué información debería poder solicitar una ciudadanía?"
    }
}

st.subheader(derecho)
st.write(contenido[derecho]["resumen"])

st.info(contenido[derecho]["pregunta"])

respuesta = st.text_area(
    "Escribe una reflexión breve",
    placeholder="Escribe aquí..."
)

if st.button("Guardar reflexión"):
    if respuesta.strip():
        st.success("Reflexión registrada en esta sesión.")
    else:
        st.warning("Escribe una reflexión antes de continuar.")
