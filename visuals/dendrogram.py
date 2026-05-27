import numpy as np
import streamlit as st
import plotly.graph_objects as go
from scipy.cluster.hierarchy import dendrogram


def plot_dendrogram(Z, cut, profiles):

    ddata = dendrogram(
        Z,
        no_plot=True
    )

    fig = go.Figure()

    line_colors = [
        '#00CC96',  # verde
        '#636EFA',  # azul
        '#EF553B',  # vermelho
        '#AB63FA',  # roxo
        '#FFA15A',  # laranja
        '#19D3F3',  # ciano
    ]

    # Adiciona linhas do dendrograma
    for i, (xs, ys) in enumerate(
        zip(
            ddata['icoord'],
            ddata['dcoord']
        )
    ):

        fig.add_trace(
            go.Scatter(

                x=xs,
                y=ys,

                mode='lines',
                line=dict(

                    color=line_colors[
                        i % len(line_colors)
                    ],
                    width=1.5
                ),

                opacity=0.75,
                hoverinfo='skip',
                showlegend=False
            )
        )

    # Alturas linkage
    distances = Z[:, 2]

    ymax = distances.max()

    
    # Bandas horizontais suaves
    bands = np.linspace(0, ymax, 8)

    for i in range(len(bands)-1):

        if i % 2 == 0:

            fig.add_hrect(
                y0=bands[i],
                y1=bands[i+1],

                fillcolor='white',
                opacity=0.03,
                line_width=0
            )

    # Linha de corte
    d1 = distances[-(cut - 1)]
    d2 = distances[-cut]

    threshold = (d1 + d2) / 2

    fig.add_hline(
        y=threshold,
        line_dash='dash',
        line_color='#3DD56D',
        line_width=1.8,
    )

    # Encontrar cruzamentos
    cross_points = []

    for xs, ys in zip(
        ddata['icoord'],
        ddata['dcoord']
    ):

        # Segmento vertical esquerdo
        x_left = xs[1]

        y_left_min = min(ys[0], ys[1])
        y_left_max = max(ys[0], ys[1])

        if y_left_min <= threshold <= y_left_max:
            cross_points.append(x_left)

        # Segmento vertical direito
        x_right = xs[2]

        y_right_min = min(ys[2], ys[3])
        y_right_max = max(ys[2], ys[3])

        if y_right_min <= threshold <= y_right_max:
            cross_points.append(x_right)

    # Ordenar pontos
    cross_points = sorted(cross_points)

    # Adicionar marcadores numerados
    for i, x_coord in enumerate(cross_points):

        fig.add_trace(
            go.Scatter(

                x=[x_coord],
                y=[threshold + ymax * 0.015],

                mode='markers+text',
                marker=dict(
                    size=26,
                    color='#FFD166',
                    line=dict(
                        color='white',
                        width=2
                    )
                ),

                text=[str(i + 1)],
                textfont=dict(
                    color='black',
                    size=12
                ),

                textposition='middle center',
                hovertemplate=(
                    f'Cluster {i+1}'
                    '<extra></extra>'
                ),

                showlegend=False
            )
        )

    # Legenda dos perfis
    profile_text = "<b>Perfis dos Clusters</b><br><br>"

    for cluster_id, profile in profiles.items():

        profile_text += (
            f"<b>{cluster_id}</b>: "
            f"{profile}<br>"
        )

    fig.add_annotation(

        xref="paper",
        yref="paper",
        x=1.02,
        y=1,

        showarrow=False,
        align="left",
        text=profile_text,
        font=dict(
            size=12,
            color="white"
        ),

        bgcolor="rgba(20,20,20,0.75)",
        bordercolor="rgba(255,255,255,0.15)",
        borderwidth=1,
        borderpad=10
    )
    
    # Layout DARK THEME
    fig.update_layout(

        title=dict(
            text=f'Dendrograma com corte para {cut} clusters',
            x=0.02,
            xanchor='left',
            font=dict(
                size=22,
                color='white'
            )
        ),

        height=650,

        # Tema escuro
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        plot_bgcolor='#161A23',

        # Margens
        margin=dict(
            l=40,
            r=40,
            t=70,
            b=40
        ),

        # Eixo X
        xaxis=dict(
            title=dict(
                text='Data Points',
                font=dict(
                    color='white'
                )
            ),

            showgrid=False,
            zeroline=False,
            showticklabels=False,
            tickfont=dict(
                color='lightgray'
            )
        ),

        # Eixo Y
        yaxis=dict(
            title=dict(
                text='Distance',
                font=dict(
                    color='white'
                )
            ),

            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray'
            )
        ),

        # Hover
        hoverlabel=dict(
            bgcolor='#222831',
            font_size=13,
            font_color='white'
        )
    )

    # Renderização Streamlit
    st.plotly_chart(
        fig,
        width='stretch'
    )