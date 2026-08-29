import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from core_validation import OperatorCapacity

# Configurações de Design Corporativo
st.set_page_config(page_title="PCP Enterprise | Control Plane", layout="wide")

# Paleta de Cores Corporativas
COLOR_PRIMARY = "#1E3A8A" # Azul Marinho
COLOR_SECONDARY = "#3B82F6" # Azul Royal
COLOR_CRITICAL = "#EF4444" # Vermelho

st.markdown(f"""
    <style>
    .main {{ background-color: #F3F4F6; }}
    .stMetric {{ background-color: white; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }}
    h1, h2, h3 {{ color: {COLOR_PRIMARY}; }}
    </style>
    """, unsafe_allow_html=True)

# Mock de Dados (Simulando a API/DB para a primeira visualização)
def load_data():
    data = {
        'Operador': ['Miguel', 'Kauan', 'Saulo', 'Marcio'],
        'Demandas_h': [80, 75, 146, 60],
        'Efetivas_h': [100, 100, 100, 100]
    }
    return pd.DataFrame(data)

df = load_data()
df['Utilização'] = (df['Demandas_h'] / df['Efetivas_h']) * 100

# --- SIDEBAR ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2344/2344132.png", width=100)
st.sidebar.title("PCP Control Plane")
page = st.sidebar.selectbox("Navegação", ["Executive Summary", "Gestão de Operadores", "Planejamento de Demanda"])

# --- PAGE: EXECUTIVE SUMMARY ---
if page == "Executive Summary":
    st.title("📊 Executive Summary - Setembro/2026")
    
    # KPIs Topo
    col1, col2, col3, col4 = st.columns(4)
    total_demand = df['Demandas_h'].sum()
    total_cap = df['Efetivas_h'].sum()
    util_global = (total_demand / total_cap) * 100
    
    col1.metric("Carga Global", f"{total_demand}h", f"{util_global:.1f}%")
    col2.metric("Capacidade Total", f"{total_cap}h")
    col3.metric("Gargalo Crítico", "Saulo", "146%", delta_color="inverse")
    col4.metric("Status Produção", "Em Risco", "SPOF Detectado")

    # Gráfico Principal
    st.subheader("Mapa de Calor de Carga por Operador")
    colors = ['#EF4444' if x > 100 else '#3B82F6' for x in df['Utilização']]
    fig = px.bar(df, x='Operador', y='Utilização', color='Utilização', 
                 color_continuous_scale=['#3B82F6', '#EF4444'],
                 text_auto='.1f')
    fig.add_hline(y=100, line_dash="dash", line_color="black", annotation_text="LIMITE OPERACIONAL")
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

# --- PAGE: GESTÃO DE OPERADORES ---
elif page == "Gestão de Operadores":
    st.title("👥 Gestão de Capacidade")
    
    # Tabela Profissional
    df_styled = df.copy()
    df_styled['Status'] = df_styled['Utilização'].apply(lambda x: "🚨 CRÍTICO" if x > 100 else "✅ ESTÁVEL")
    st.table(df_styled[['Operador', 'Demandas_h', 'Efetivas_h', 'Utilização', 'Status']])

# --- PAGE: PLANEJAMENTO DE DEMANDA ---
elif page == "Planejamento de Demanda":
    st.title("📅 Planejamento de Demandas")
    st.info("Módulo de redistribuição de OPs em desenvolvimento. Aqui você poderá mover cargas do Saulo para o Marcio.")
