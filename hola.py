import os
import time
from datetime import date
import streamlit as st

# 1. Configuración de la página
st.set_page_config(page_title="For my love", page_icon="❤️")

# --- FONDO ROSA BEBÉ ---
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFE4E1;
    }
    </style>
    """,
    unsafe_allow_html=True
)
# -----------------------

# 2. Encabezado
st.title("💖 Hola mi amor! Tengo un mensaje para vos")
st.write("Te gane de mano con el programita en Python 😜")

# --- MÚSICA DE FONDO ---
st.write("🎵 **Esta cancion me hace acordar a nosotros <3**")

# Nombre exacto de tu archivo dentro de la carpeta python
nombre_archivo = "cancion.mp3" 
ruta_cancion = os.path.join(os.path.dirname(__file__), nombre_archivo)

if os.path.exists(ruta_cancion):
    st.audio(ruta_cancion)
else:
    st.warning(f"⚠️ No se encontró '{nombre_archivo}'. Asegurate de guardar la canción en la misma carpeta que hola.py.")

st.divider()

import streamlit.components.v1 as components

# 3. Botón interactivo
if st.button("Queres ver una sorpresa???"):
    # Inyectamos una animación de lluvia de corazones
    components.html(
        """
        <script>
        function crearCorazon() {
            const corazon = document.createElement('div');
            const emojis = ['❤️', '💖', '💕', '💗', '💓', '✨'];
            corazon.innerText = emojis[Math.floor(Math.random() * emojis.length)];
            
            // Estilos del corazón
            corazon.style.position = 'fixed';
            corazon.style.top = '-20px';
            corazon.style.left = Math.random() * 100 + 'vw';
            corazon.style.fontSize = (Math.random() * 20 + 20) + 'px';
            corazon.style.zIndex = '9999';
            corazon.style.pointerEvents = 'none';
            corazon.style.transition = 'transform 3s linear, opacity 3s linear';
            
            window.parent.document.body.appendChild(corazon);

            // Animar caída
            setTimeout(() => {
                corazon.style.transform = `translateY(105vh) rotate(${Math.random() * 360}deg)`;
                corazon.style.opacity = '0';
            }, 50);

            // Borrar elemento al finalizar
            setTimeout(() => {
                corazon.remove();
            }, 3200);
        }

        // Generar varios corazones con desfase
        for (let i = 0; i < 35; i++) {
            setTimeout(crearCorazon, i * 120);
        }
        </script>
        """,
        height=0,
    )

st.subheader("¿Cuál es el plan que MASSS ganas tenés de que hagamos juntos?")
opcion = st.selectbox(
    "¿Qué plan te gusta más?",
    ["Mates en la cama", "Noche de pelis", "Salir a comer algo rico", "Pasear agarraditos de la mano", "Todos obvioooo!!!!"]
)

# 4. Confirmación del plan con trampa
if st.button("Confirmar plan", key="btn_confirmar"):
    if opcion != "Todos obvioooo!!!!":
        # Cartel si intenta elegir otra opción
        st.error("❌ Opción incorrecta!! Pensa mejor....")
    else:
        # Solo se ejecuta si elige "Todos obvioooo!!!!"
        with st.spinner("Procesando tu elección..."):
            time.sleep(1)
        st.write(f" Jujuuuuuu. Queda agendado! Ojalá lo podamos hacer pronto.")
        
        st.write("") # Espaciador

# --- TEXTO PREVIO ---
        st.write("Un pequeño recordatorio..... Sabias que???...")
        
        # --- CUENTA REGRESIVA ANIVERSARIO (Ahora bien guardada dentro del botón) ---
        fecha_aniversario = date(2026, 10, 11)
        dias_faltantes = (fecha_aniversario - date.today()).days
        
        if dias_faltantes > 0:
            st.markdown(
                f"""
                <div style="
                    background-color: #FFF0F5;
                    border: 2px solid #FF69B4;
                    border-radius: 15px;
                    padding: 20px;
                    text-align: center;
                    box-shadow: 2px 2px 10px rgba(255, 105, 180, 0.2);
                    margin-top: 15px;">
                    <h2 style="color: #D81B60; margin: 0; font-size: 22px;">
                         Contando los días para nuestro aniversario!!! 🤞💖
                    </h2>
                    <p style="color: #C2185B; font-size: 32px; font-weight: bold; margin: 10px 0 0 0;">
                        ¡Faltan {dias_faltantes} días! ⌛
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
        elif dias_faltantes == 0:
            st.balloons()
            st.success("🎉 ¡HOY ES NUESTRO ANIVERSARIO! ¡FELIZ DÍA MI AMOR! 💖")
        else:
            st.info("💕 ¡Ya pasamos este aniversario celebrando juntos!")

st.divider()

# 5. Botón desplegable para el mensaje final
with st.expander("👉 Hacé clic acá para ver un último mensaje..."):
    st.markdown(
        """
        <h1 style='text-align: center; color: #ff4b4b;'>
            💖 ¡TE AMO! y te extraño a lot 💖
        </h1>
        <h3 style='text-align: center;'>
            💕 💕 💕 💕 💕 💕 💕
        </h3>
        """, 
        unsafe_allow_html=True
    )

