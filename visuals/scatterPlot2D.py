import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from sklearn.decomposition import PCA


def plot_clusters_2d(
    df_pca,
    clusters,
    algorithm="ward",
    profiles=None
):
    # Redução PCA
    pca_2d = PCA(n_components=2)
    X_2d = pca_2d.fit_transform(df_pca)

    # DataFrame base
    plot_df = pd.DataFrame({
        'PC1': X_2d[:, 0],
        'PC2': X_2d[:, 1],
        'cluster': clusters
    })

    # Pontos médios dos clusters
    centroids_df = (
        plot_df
        .groupby('cluster')[['PC1', 'PC2']]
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
            go.Scatter(

                x=subset['PC1'],
                y=subset['PC2'],

                mode='markers',
                name=cluster_name,
                text=[c] * len(subset),
                hovertemplate=(
                    '<b>Cluster %{text}</b><br>'
                    'PC1: %{x:.2f}<br>'
                    'PC2: %{y:.2f}'
                    '<extra></extra>'
                ),

                marker=dict(
                    size=7,
                    color=cluster_colors[
                        i % len(cluster_colors)
                    ],
                    opacity=0.75,
                    line=dict(
                        width=0.5,
                        color='white'
                    )
                )
            )
        )

    # Marcadores dos centróides
    fig.add_trace(
        go.Scatter(

            x=centroids_df['PC1'],
            y=centroids_df['PC2'],

            mode='markers',
            name='Pontos Médios',
            customdata=centroids_df['cluster'],
            hovertemplate=(
                '<b>Cluster %{customdata}</b>'
                '<extra></extra>'
            ),

            marker=dict(
                size=28,
                color='#FFD166',
                line=dict(
                    color='white',
                    width=2
                )
            )
        )
    )

    # Números dos centróides
    fig.add_trace(
        go.Scatter(
            x=centroids_df['PC1'],
            y=centroids_df['PC2'],

            mode='text',
            text=centroids_df['cluster'],
            textposition='middle center',
            textfont=dict(
                color='black',
                size=12
            ),
            showlegend=False,
            hoverinfo='skip'
        )
    )

    # Título
    title_text = (
        "Clusters com K-Means"
        if algorithm == "kmeans"
        else "Clusters com Método Hierárquico de Ward"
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
        plot_bgcolor='#161A23',
        height=700,
        margin=dict(
            l=40,
            r=40,
            t=70,
            b=40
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

        xaxis=dict(
            title='PC1',
            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray'
            )
        ),

        yaxis=dict(
            title='PC2',
            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray'
            )
        )
    )

    # Renderização
    st.plotly_chart(
        fig,
        width='stretch'
    )