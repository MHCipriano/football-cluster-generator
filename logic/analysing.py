import streamlit as st
import pandas as pd

from scipy.cluster.hierarchy import fcluster
from sklearn.cluster import KMeans
from sklearn.metrics import davies_bouldin_score, silhouette_score 

# Função de geração e retorno das métricas de avaliação dos agrupamentos
def analyze_clustering(df_pca, ks_values, pca_var, n_components, Z=None):
    
    results = []
    
    for k in ks_values:

        if Z is not None:
            # Hierárquico com Ward
            labels = fcluster(Z, t=k, criterion='maxclust')
        else:    
            # K-Means
            kmeans = KMeans(n_clusters=k, random_state=42)
            labels = kmeans.fit_predict(df_pca)

        db_index = davies_bouldin_score(df_pca, labels)
        sil_score = silhouette_score(df_pca, labels)

        results.append({
            "variance": pca_var,
            "n_components": n_components,
            "k": k,
            "bouldin": db_index,
            "silhouette": sil_score,
        })
        
    results_df = pd.DataFrame(results)
        
    
    # Threshold dinâmico DBI
    sorted_dbi = (
        results_df["bouldin"]
        .sort_values()
        .reset_index(drop=True)
    )

    if len(sorted_dbi) >= 2:
        dbi_threshold = (sorted_dbi.min() +
                         sorted_dbi.max()) / 2
    else:
        dbi_threshold = sorted_dbi.max() + 0.05

    # Melhores ks DBI  
    best_ks_dbi = set(

        results_df[
            results_df["bouldin"] <= dbi_threshold
        ]["k"]
        .unique()
    )

    # Threshold dinâmico Silhouette
    sorted_silhouette = (
        results_df["silhouette"]
        .sort_values(ascending=False)
        .reset_index(drop=True)
    )

    if len(sorted_silhouette) >= 2:
        silhouette_threshold = (sorted_silhouette.min() +
                                sorted_silhouette.max()) / 2
    else:
        silhouette_threshold = sorted_silhouette.min() - 0.005

    # Melhores ks Silhouette
    best_ks_silhouette = set(

        results_df[
            results_df["silhouette"] >= silhouette_threshold
        ]["k"]
        .unique()
    )

    # Interseção dos melhores ks
    best_ks = sorted(
        best_ks_dbi.intersection(best_ks_silhouette)
    )

    # Retorno dos resultados e thresholds
    return (
        results_df,
        dbi_threshold,
        silhouette_threshold,
        best_ks
    )