import streamlit as st

def select_cluster_method(page):

    algorithm_label = st.sidebar.radio(
        "ALGORITMO DE CLUSTERIZAÇÃO:",
        options=[
            "Hierárquico com Ward",
            "K-Means"
        ],
        index=0  # padrão = Ward
    )

    # valor interno do algoritmo
    algorithm = (
        "ward"
        if algorithm_label == "Hierárquico com Ward"
        else "kmeans"
    )

    # Para page=1 somente interessa o algoritmo, não o K
    if page == 1:
        k = None
        cluster_method = None
    
    else:
        # Seleção de K
        k = st.sidebar.selectbox(
            "QTD de CLUSTERS (K):",
            options= [5,6,7,8,9,10,11] if page!=3
                else [5,6,7] if algorithm == "kmeans"
                else [5, 6, 7, 8],
            index=2  # padrão = 7
        )

        # Nome da coluna de cluster
        cluster_method = f"cluster_{algorithm}_k{k}"
    
    return k, algorithm, cluster_method