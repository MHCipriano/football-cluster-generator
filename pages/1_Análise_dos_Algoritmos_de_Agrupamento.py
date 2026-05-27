import streamlit as st
import pandas as pd

from data.constants import columns_hide, ks_values
from utils.selector import select_cluster_method
from logic.analysing import analyze_clustering
from logic.clustering import pca_reduction, fit_ward
from visuals.simpleDendrogram import plot_simple_dendrogram
from visuals.pcaPlot import plot_cumulative_variance
from visuals.kaiserPlot import plot_kaiser_scree
from visuals.metricsPlot import plot_metric_analysis

# configuração da página
st.set_page_config(
    page_title="Gerador de Agrupamentos",
    layout="wide"
)

# Carregamento do dataframe para manipulação dos dados
df = pd.read_csv("data/bigFive2425_sofascore_norm113.csv")

# Seleção de método de clusterização
_, algorithm, _ = select_cluster_method(1)

# Minutagem mínima (ponto de corte)
minutes_min = st.sidebar.slider(
    "Manter registros de jogadores com 'Minutos Jogados' superior a:",
    min_value=90,
    max_value=900,
    value=450,
    step=90
)
df = df[df['minutesPlayed'] > minutes_min]

st.sidebar.info(f"Estatísticas de {len(df)} jogadores")

# Coleta de dados para construção dos gráficos analíticos
(df_pca, pca_fit, eigenvalues, num_components,
 var_acumulada) = pca_reduction(df, columns_hide)

Z = fit_ward(df_pca) if algorithm == "ward" else None

(analyze_results, threshold_dbi, threshold_silhouette, best_ks) = analyze_clustering(
    df_pca, ks_values, var_acumulada, num_components, Z)

best_ks_text = ", ".join(str(k) for k in sorted(best_ks))

# Botão para acionar construção dos gráficos analíticos
generate_button = st.button("Gerar Gráficos Analíticos")

# Acionamento do botão
if generate_button:

    # informações do modelo escolhido
    st.sidebar.write("Usando PCA com critério de Kaiser:")
    st.sidebar.info(f"Variância Acumulada: {var_acumulada:.2%}")
    st.sidebar.info(f"Componentes Retidos: {num_components}")
    st.sidebar.write("Melhores particões (K):")
    st.sidebar.info(best_ks_text)


    # Área para exibição dos gráficos analíticos
    aba1, aba2, aba3, aba4 = st.tabs([
            "Análise de Componentes Principais (PCA)",
            "Índice de Davies-Bouldin (DBI)",
            "Coeficiente de Silhueta (Silhouette Score)",
            "Dendrograma (Hierarchical Agglomerative Clustering)"
            ])

    with aba1:
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("Critério de Kaiser para seleção do número de componentes:")
            plot_kaiser_scree(eigenvalues, num_components)
        
        with col2:
            st.write("Curva de Variância Acumulada:")
            plot_cumulative_variance(pca_fit, num_components, var_acumulada)

    with aba2:
        metric = "bouldin"
        plot_metric_analysis(analyze_results, metric, threshold_dbi, algorithm)
        
    with aba3:
        metric = "silhouette"
        plot_metric_analysis(analyze_results, metric, threshold_silhouette, algorithm)
        
    with aba4:
        
        if Z is not None:
            plot_simple_dendrogram(Z, best_ks)
        else:
            st.warning("Dendrograma não disponível para o método de clusterização selecionado.")
    