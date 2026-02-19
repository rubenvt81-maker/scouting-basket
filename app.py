import streamlit as st
import pandas as pd
import os
from datetime import datetime

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Scouting Basket Formación", layout="wide", page_icon="🏀")

st.title("🏀 Ficha de Scouting - Jugadores en Formación")
st.markdown("---")

# --- FORMULARIO DE ENTRADA DE DATOS ---
with st.form("ficha_scouting_form", clear_on_submit=False):
    
    # 1. IDENTIFICACIÓN
    st.header("1. Identificación y Bio")
    
    col_id1, col_id2 = st.columns(2)
    with col_id1:
        nombre = st.text_input("Nombre y Apellidos del Jugador", placeholder="Ej: Juan Pérez")
        club = st.text_input("Club de Origen")
        genero = st.radio("Género", ["Masculino", "Femenino"], horizontal=True)
        
    with col_id2:
        categoria = st.select_slider("Categoría", options=["Infantil", "Cadete", "Junior"], value="Cadete")
        nacimiento = st.slider("Año de Nacimiento", 2005, 2018, 2008)
        altura = st.slider("Altura (cm)", 130, 220, 180)
        envergadura = st.slider("Envergadura (cm)", 130, 230, 185)
        seleccion = st.checkbox("Selección Asturiana")

    st.markdown("---")

    # 2. FÍSICO
    st.header("2. Valoración Física")
    c_fis1, c_fis2 = st.columns(2)
    
    with c_fis1:
        st.subheader("📏 Altura / Proyección")
        val_altura = st.slider("Percentil Altura", 1, 5, 3)
        st.markdown("""
        * **5⭐** Percentil 95
        * **4⭐** Percentil 90
        * **3⭐** Percentil 85
        * **2⭐** Percentil 80
        * **1⭐** Menos de 80
        """)

    with c_fis2:
        st.subheader("💪 Estado Físico")
        val_fisico = st.slider("Nivel Atlético", 1, 5, 3)
        st.markdown("""
        * **5⭐** Atlético explosivo fuerte. Mejores de su liga y ligas superiores.
        * **4⭐** Destaca por encima de todos en su categoría.
        * **3⭐** Nivel medio entre los mejores jugadores de su año.
        * **2⭐** Nivel medio de la liga.
        * **1⭐** No da nivel.
        """)

    obs_fisico = st.text_area("📝 Observaciones Físicas", height=100, placeholder="Familia, si tiene rasgos de adulto...")

    st.markdown("---")

    # 3. TÉCNICA
    st.header("3. Valoración Técnica")
    col_t1, col_t2 = st.columns([2, 1])
    with col_t1:
        st.markdown("Marque los registros que el jugador **DOMINA**:")
        cc1, cc2 = st.columns(2)
        with cc1:
            chk_bote = st.checkbox("Bote / Manejo", key="tec_bote")
            chk_skills = st.checkbox("Skills (Recursos)", key="tec_skills")
        with cc2:
            chk_tiro = st.checkbox("Mecánica de Tiro", key="tec_tiro")
            chk_def_mec = st.checkbox("Mecanismos de Defensa", key="tec_def")
            
    with col_t2:
        st.info("""
        **Criterio de puntuación:**
        * **5⭐** Domina 4 de 4.
        * **4⭐** Domina 3 de 4.
        * **3⭐** Domina 2 de 4.
        * **2⭐** Domina 0-1 pero es funcional.
        * **1⭐** Nivel muy bajo.
        """)

    obs_tecnica = st.text_area("📝 Observaciones Técnicas", height=100)

    st.markdown("---")

    # 4. TÁCTICA / COMPORTAMIENTO EN PISTA
    st.header("4. Comportamiento en Pista (IQ)")
    col_iq1, col_iq2 = st.columns([2, 1])
    with col_iq1:
        st.markdown("Marque las capacidades que el jugador **DOMINA**:")
        ci1, ci2 = st.columns(2)
        with ci1:
            chk_lider = st.checkbox("Líder en ataque / No se esconde", key="tac_lider")
            chk_vision = st.checkbox("Visión de Juego", key="tac_vision")
        with ci2:
            chk_decision = st.checkbox("Buena toma de decisión", key="tac_dec")
            chk_lec_def = st.checkbox("Buena lectura defensiva", key="tac_lec")
            
    with col_iq2:
        st.info("""
        **Criterio de puntuación:**
        * **5⭐** Domina 4 de 4.
        * **4⭐** Domina 3 de 4.
        * **3⭐** Domina 2 de 4.
        * **2⭐** Domina 0-1 funcional.
        * **1⭐** Por debajo de la media.
        """)

    obs_tactica = st.text_area("📝 Observaciones Comportamiento en Pista", height=100)

    st.markdown("---")

    # 5. CARÁCTER
    st.header("5. Carácter")
    obs_caracter = st.text_area("📝 Observaciones de Carácter", height=100)

    st.markdown("---")

    # 6. EVOLUCIÓN 
    st.header("6. Seguimiento y Evolución")
    obs_evolucion = st.text_area("📈 Evolución del Jugador", height=100, placeholder="Seguimiento a lo largo de los meses...")

    st.markdown("---")
    
    # BOTÓN DE GUARDADO
    submitted = st.form_submit_button("💾 GUARDAR FICHA EN EXCEL/CSV", type="primary")

## --- LÓGICA DE GUARDADO ---
archivo_csv = 'base_datos_scouting.csv'

if submitted:
    if not nombre:
        st.error("⚠️ ¡Ojo! Falta poner el nombre del jugador.")
    else:
        # CÁLCULO DE ESTRELLAS TÉCNICAS
        suma_tec = sum([chk_bote, chk_skills, chk_tiro, chk_def_mec])
        estrellas_tec = max(1, suma_tec + 1 if suma_tec < 4 else 5)
        
        # CÁLCULO DE ESTRELLAS TÁCTICAS
        suma_tac = sum([chk_lider, chk_vision, chk_decision, chk_lec_def])
        estrellas_tac = max(1, suma_tac + 1 if suma_tac < 4 else 5)

        # PREPARAR DATOS
        nuevo_registro = {
            "Fecha": datetime.now().strftime("%Y-%m-%d"),
            "Nombre": nombre,
            "Club": club,
            "Genero": genero,
            "Categoria": categoria,
            "Altura": altura,
            "Envergadura": envergadura,
            "Nacimiento": nacimiento,
            "Seleccion": "SI" if seleccion else "NO",
            "Nota_Altura": val_altura,
            "Nota_Fisico": val_fisico,
            "Obs_Fisico": obs_fisico,
            "Nota_Tecnica": estrellas_tec,
            "Obs_Tecnica": obs_tecnica,
            "Nota_Tactica": estrellas_tac,
            "Obs_Tactica": obs_tactica,
            "Obs_Caracter": obs_caracter,
            "Evolucion": obs_evolucion
        }
        
        df_nuevo = pd.DataFrame([nuevo_registro])
        
        if os.path.exists(archivo_csv):
            df_existente = pd.read_csv(archivo_csv, sep=';', encoding='utf-8-sig')
            df_final = pd.concat([df_existente, df_nuevo], ignore_index=True)
            df_final.to_csv(archivo_csv, index=False, sep=';', encoding='utf-8-sig')
        else:
            df_nuevo.to_csv(archivo_csv, index=False, sep=';', encoding='utf-8-sig')
            
        st.success(f"✅ ¡Ficha de {nombre} guardada correctamente!")
        st.info(f"📊 Resultados Calculados -> Técnica: {estrellas_tec}⭐ | Táctica: {estrellas_tac}⭐")

# --- VISUALIZAR DATOS ---
st.markdown("---")
st.header("📂 Base de Datos Acumulada")

if st.checkbox("Mostrar Tabla de Jugadores", key="show_table"):
    if os.path.exists(archivo_csv):
        df = pd.read_csv(archivo_csv, sep=';', encoding='utf-8-sig')
        st.dataframe(df)
    else:
        st.warning("Aún no hay jugadores guardados.")

# --- BOTÓN PARA DESCARGAR EL CSV ---
st.markdown("---")
st.header("📥 Exportar Datos")
if os.path.exists(archivo_csv):
    with open(archivo_csv, 'rb') as f:
        st.download_button(
            label="Descargar Base de Datos (CSV para Excel)",
            data=f,
            file_name=f"scouting_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime='text/csv',
            type="primary",
            key="download_btn"
        )
else:
    st.info("No hay archivo disponible para descargar todavía.")