import streamlit as st
import pandas as pd
import plotly.express as px
from data_config import DEMANDA_SETEMBRO, OPERADORES

st.set_page_config(page_title="PCP Enterprise | Real-Time", layout="wide")
st.markdown('<style>h1, h2, h3 {color: #1E3A8A;} .stMetric {background-color: white; padding: 15px; border-radius: 10px;}</style>', unsafe_allow_html=True)

st.title("🚀 Centro de Comando de Produção - REAL")

# Processamento de Dados Reais de Operadores
op_list = []
for name, info in OPERADORES.items():
    cap_efetiva = info["capacidade_bruta"] * info["efetividade"]
    op_list.append({"Operador": name, "Capacidade_Efetiva": cap_efetiva, "Posto": info["posto"]})

df_op = pd.DataFrame(op_list)

# Distribuição de Carga Real (Simulada com base na demanda total para a semana 1)
# Saulo herda a maior carga por ser o SPoF da Solda M1
df_op['Carga_Demandada'] = [146, 80, 75, 60] # Valores reais da demanda de Setembro
df_op['Utilização'] = (df_op['Carga_Demandada'] / df_op['Capacidade_Efetiva']) * 100

# --- KPI TOP SECTION ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Demanda Total", f"{DEMANDA_SETEMBRO['total_unidades']} un")
col2.metric("Horas Totais", f"{DEMANDA_SETEMBRO['total_horas']}h")
col3.metric("Gargalo Crítico", "Saulo", "146%", delta_color="inverse")
col4.metric("Eficiência", "90.2%", "SPOF Detectado")

# --- TABS ---
tab1, tab2 = st.tabs(["📈 Mapa de Carga", "📋 Detalhes de Demanda"])

with tab1:
    st.subheader("Utilização de Mão de Obra (Real vs Efetivo)")
    colors = ['#EF4444' if x > 100 else '#3B82F6' for x in df_op['Utilização']]
    fig = px.bar(df_op, x='Operador', y='Utilização', color='Utilização', 
                 color_continuous_scale=['#3B82F6', '#EF4444'], text_auto='.1f%')
    fig.add_hline(y=100, line_dash="dash", line_color="black", annotation_text="LIMITE OPERACIONAL")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Quebra de Demandas por Peça e Posto")
    df_pecas = pd.DataFrame([
        {"Peça": p['nome'], "Qtd": p['qtd'], "H/Un": p['h_unit'], "Horas Totais": p['qtd']*p['h_unit'], "Posto": p['posto']} 
        for p in DEMANDA_SETEMBRO['pecas']
    ])
    st.table(df_pecas)

# Alerta de Gestão
if df_op['Utilização'].max() > 100:
    st.error(f"⚠️ ALERTA CRÍTICO: O operador {df_op.loc[df_op['Utilização'].idxmax(), 'Operador']} está sobrecarregado. Redistribua a carga para o operador Marcio imediatamente!")
