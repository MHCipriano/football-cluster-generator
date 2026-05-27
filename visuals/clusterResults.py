import pandas as pd
import streamlit as st

from utils.profiling import cluster_profiler
from data.profiles import PROFILES

def display_cluster_results(df, minutes_min, cluster_method):

    # identificar clusters
    clusters = sorted(df['cluster'].unique())
    
    # identificar perfil dos clusters
    position_crosstable = pd.crosstab(
        df['cluster'],
        df['Pos'],
        normalize='index'
    ) * 100

    if minutes_min == 450 and (cluster_method in PROFILES):
        profiles = PROFILES.get(cluster_method, {})
    else :
        profiles = cluster_profiler(position_crosstable)

    # montar tabela de distribuição nos clusters
    distribution_rows = []
    
    for c in clusters:

        subset = df[df['cluster'] == c]

        row = {
            "Cluster": c,
            "Qtd. Jogadores": len(subset),
            "Perfil": profiles.get(c,"Sem perfil")
        }
        
        pos_percentages = position_crosstable.loc[c].to_dict()
        row.update(pos_percentages)
        
        distribution_rows.append(row)

    # dataframe (tabela final) da distribuição nos clusters
    cluster_distribution = pd.DataFrame(distribution_rows)

    # Layout em colunas
    col1, col2 = st.columns([1.5, 2.5])

    # Legenda
    with col1:

        st.subheader("Legenda")
            
        position_legend = pd.DataFrame({
                "Sigla": ["GK", "DF", "MF", "FW"],
                "Posição": ["Goleiro","Defensor", "Meio-campista", "Atacante"]
            })
                
        df_show = position_legend.T.copy()
        html_table = df_show.to_html(header=False)

        st.markdown(html_table, unsafe_allow_html=True)
        
        

    # Tabela de distribuição nos Clusters
    table_height = min((len(cluster_distribution) * 35) + 38, 500) # ajusta altura da tabela conforme número de clusters, com limite máximo de 500px
        
    st.subheader("Distribuição por Cluster")
            
    st.dataframe(
        cluster_distribution.style.format("{:.1f}%",
            subset=position_crosstable.columns),
            width='stretch',
            height=table_height,
            hide_index=True
    )
        
    return clusters, profiles
