import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from sklearn.decomposition import PCA


def plot_clusters_3d(
    df_pca,
    clusters,
    algorithm="ward",
    profiles=None
):
    # Redução PCA
    pca_3d = PCA(n_components=3)
    X_3d = pca_3d.fit_transform(df_pca)

    # DataFrame base
    plot_df = pd.DataFrame({
        'PC1': X_3d[:, 0],
        'PC2': X_3d[:, 1],
        'PC3': X_3d[:, 2],
        'cluster': clusters
    })

    # Pontos médios dos clusters
    centroids_df = (
        plot_df
        .groupby('cluster')[['PC1', 'PC2', 'PC3']]
        .mean()
        .reset_index()
    )

    unique_clusters = sorted(
        plot_df['cluster'].unique()
    )

    # Figura
    fig = go.Figure()

    # Paleta de cores
    cluster_colors = [
        '#00CC96',
        '#EF553B',
        '#636EFA',
        '#AB63FA',
        '#FFA15A',
        '#19D3F3',
        '#FF6692',
        '#B6E880',
        '#FECB52',
        '#8DD3C7',
        '#FB8072'
    ]

    # Scatter dos clusters
    for i, c in enumerate(unique_clusters):

        subset = plot_df[
            plot_df['cluster'] == c
        ]

        cluster_name = f'Cluster {c}'

        if profiles is not None:
            cluster_name += (
                f' - {profiles.get(c, "")}'
            )

        fig.add_trace(
            go.Scatter3d(

                x=subset['PC1'],
                y=subset['PC2'],
                z=subset['PC3'],

                mode='markers',
                name=cluster_name,
                text=[c] * len(subset),
                hovertemplate=(
                    '<b>Cluster %{text}</b><br>'
                    'PC1: %{x:.2f}<br>'
                    'PC2: %{y:.2f}<br>'
                    'PC3: %{z:.2f}'
                    '<extra></extra>'
                ),

                marker=dict(
                    size=5,
                    color=cluster_colors[
                        i % len(cluster_colors)
                    ],
                    opacity=0.55
                )
            )
        )

    # Marcadores dos pontos médios

    fig.add_trace(
        go.Scatter3d(

            x=centroids_df['PC1'],
            y=centroids_df['PC2'],
            z=centroids_df['PC3'],

            mode='markers',
            name='Pontos Médios',
            customdata=centroids_df['cluster'],
            hovertemplate=(
                '<b>Cluster %{customdata}</b>'
                '<extra></extra>'
            ),

            marker=dict(
                size=10,
                color='#FFD166',
                line=dict(
                    color='white',
                    width=2
                )
            )
        )
    )

    # Textos dos pontos médios
    fig.add_trace(
        go.Scatter3d(

            x=centroids_df['PC1'],
            y=centroids_df['PC2'],
            z=centroids_df['PC3'],

            mode='text',
            text=centroids_df['cluster'],
            textposition='middle center',
            textfont=dict(
                color='black',
                size=14
            ),
            showlegend=False,
            hoverinfo='skip'
        )
    )

    # Título
    title_text = (
        "Clusters 3D com K-Means"
        if algorithm == "kmeans"
        else "Clusters 3D com Método Hierárquico de Ward"
    )

    # Layout
    fig.update_layout(

        title=dict(
            text=title_text,
            x=0.02,
            xanchor='left',
            font=dict(
                size=22,
                color='white'
            )
        ),

        template='plotly_dark',
        paper_bgcolor='#0E1117',
        height=800,
        margin=dict(
            l=0,
            r=0,
            t=60,
            b=0
        ),

        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            font=dict(
                color='white',
                size=12
            )
        ),

        hoverlabel=dict(
            bgcolor='#222831',
            font_size=13,
            font_color='white'
        ),

        scene=dict(
            bgcolor='#161A23',
            xaxis=dict(
                title='PC1',
                backgroundcolor='#161A23',
                gridcolor='rgba(255,255,255,0.08)',
                showbackground=True,
                zerolinecolor='rgba(255,255,255,0.15)',
                tickfont=dict(
                    color='lightgray'
                ),
                title_font=dict(
                    color='white'
                )
            ),

            yaxis=dict(
                title='PC2',
                backgroundcolor='#161A23',
                gridcolor='rgba(255,255,255,0.08)',
                showbackground=True,
                zerolinecolor='rgba(255,255,255,0.15)',
                tickfont=dict(
                    color='lightgray'
                ),
                title_font=dict(
                    color='white'
                )
            ),

            zaxis=dict(
                title='PC3',
                backgroundcolor='#161A23',
                gridcolor='rgba(255,255,255,0.08)',
                showbackground=True,
                zerolinecolor='rgba(255,255,255,0.15)',
                tickfont=dict(
                    color='lightgray'
                ),
                title_font=dict(
                    color='white'
                )
            )
        )
    )

    # Renderização
    st.plotly_chart(
        fig,
        width='stretch'
    )