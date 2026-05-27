import streamlit as st
import pandas as pd

from data.profiles import PROFILES
from data.constants import columns_hide
from utils.selector import select_cluster_method
from logic.clustering import clustering_aplication
from visuals.dendrogram import plot_dendrogram
from visuals.clusterResults import display_cluster_results
from visuals.scatterPlot2D import plot_clusters_2d
from visuals.scatterPlot3D import plot_clusters_3d

# configuração da página
st.set_page_config(
    page_title="Gerador de Agrupamentos",
    layout="wide"
)

# Carregamento do dataframe para manipulação dos dados
df = pd.read_csv("data/bigFive2425_sofascore_norm113.csv")

# Seleção de método de clusterização
k, algorithm, cluster_method = select_cluster_method(page=2)

# Minutagem mínima (ponto de corte)
minutes_min = st.sidebar.slider(
    "Manter registros de jogadores com 'Minutos Jogados' superior a:",
    min_value=90,
    max_value=900,
    value=450,
    step=90
)
df = df[df['minutesPlayed'] > minutes_min]

# informações do modelo escolhido
st.sidebar.markdown("---")
st.sidebar.title("Informações do Modelo")
st.sidebar.info(f"{len(df)} jogadores disponíveis")


# Botão para gerar agrupamento
generate_button = st.button("Gerar Agrupamento")

# Acionamento do botão gerar agrupamento
if generate_button:

    # Aplicar clusterização
    (df_clustering, num_components, var_acumulada,
     Z, df_pca) = clustering_aplication(df, algorithm, k, columns_hide)
     
    # Carregar base de dados pré-clusterizada para comparação
    if minutes_min == 450 and cluster_method in PROFILES:
        df_clustering = pd.read_csv("data/bigFive2425_cut450_var75.csv").rename(
            columns={cluster_method: "cluster"} )
    
    # Resultado do PCA
    st.sidebar.info(f"Variância Acumulada (PCA): {var_acumulada:.2%}")
    st.sidebar.info(f"Componentes Retidos (PCA): {num_components}")

    aba1, aba2, aba3, aba4, aba5 = st.tabs([
        "Resultado do agrupamento",
        "Exemplos de jogadores",
        "Dendrograma",
        "Gráfico de dispersão 2D",
        "Gráfico de dispersão 3D"])
    
    # Exibe resultados do agrupamento
    with aba1:
        clusters, profiles = display_cluster_results(
            df_clustering, minutes_min, cluster_method)

    # Exibe exemplos de jogadores por cluster
    with aba2:
        key_columns = ['player','team','Age','Pos', 'rating']
        
        # Layout em colunas
        cols_por_linha = 2
        cols = st.columns(cols_por_linha)

        for i, c in enumerate(clusters):
            
            subset = df_clustering[df_clustering['cluster'] == c][key_columns]
            
            col_atual = cols[i % cols_por_linha]
            
            with col_atual:

                st.write(f"Cluster {c} - {profiles.get(c,'Sem perfil')}")
                st.dataframe(subset.sample(3), width='stretch', hide_index=True)
                
    with aba3:
        if Z is not None:
            plot_dendrogram(Z, k, profiles)
        else:
            st.warning("Dendrograma não disponível para o método de clusterização selecionado.")
    
    with aba4:
        plot_clusters_2d(
            df_pca,
            df_clustering['cluster'],
            algorithm,
            profiles,
        )
    
    with aba5:
        plot_clusters_3d(
            df_pca,
            df_clustering['cluster'],
            algorithm,
            profiles,
        )