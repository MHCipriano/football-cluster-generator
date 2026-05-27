
import streamlit as st

st.set_page_config(
    page_title="Football Cluster Generator",
    page_icon="⚽",
    layout="wide"
)

# HERO
st.markdown("""
# ⚽ Football Cluster Generator

### Clusterização, PCA e geração inteligente de equipes de futebol

Uma aplicação interativa desenvolvida a partir de um TCC na área de Ciência da Computação, com foco na análise tática e balanceamento automatizado de equipes utilizando técnicas de aprendizado de máquina.
""")


st.markdown("---")

# CONTEXTO
col1, col2 = st.columns([1.3, 1])

with col1:

    st.markdown("""
    ## 📘 Sobre o projeto

    O sistema explora técnicas de redução de dimensionalidade, clusterização e análise estatística para identificar perfis de jogadores de futebol e construir agrupamentos equilibrados de forma automatizada.

    Busca-se transformar métricas de desempenho dos jogadores em representações táticas interpretáveis, identificando estruturas de grupos para permitir a montagem de equipes balanceadas com critérios configuráveis.
    """)

with col2:

    st.info("""
    **Pipeline Analítico**

    - Redução de dimensionalidade (PCA)
    - Clusterização (Hierárquica e K-Means)
    - Métricas de avaliação dos agrupamentos
    - Análise de coerência dos perfis
    - Algoritmo de geração de equipes balanceadas
    """)


st.markdown("---")

# FUNCIONALIDADES
st.markdown("## Funcionalidades")

f1, f2, f3 = st.columns(3)

with f1:

    st.markdown("""
    ### 📊 Análise de Clusters

    - Visualização 2D e 3D
    - Dendrogramas interativos
    - Perfis táticos automáticos
    - Exploração de métricas
    """)

with f2:

    st.markdown("""
    ### ⚙️ Geração de Agrupamentos

    - Aplicação de PCA
    - Escolha de algoritmos
    - Ajuste de parâmetros
    - Comparação entre métodos
    """)

with f3:

    st.markdown("""
    ### 🧩 Montagem de Equipes

    - Equipes balanceadas
    - Controle por clusters
    - Filtros personalizados
    - Seleção probabilística
    """)

# FOOTER
st.markdown("""
---
<div style='text-align: center; color: gray;'>

Football Cluster Generator  
Projeto desenvolvido por <b>Marcello Cipriano</b>

</div>
""", unsafe_allow_html=True)