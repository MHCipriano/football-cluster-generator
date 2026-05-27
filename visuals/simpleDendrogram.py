import numpy as np
import streamlit as st
import plotly.graph_objects as go

from scipy.cluster.hierarchy import dendrogram


def plot_simple_dendrogram(
    Z,
    best_ks=None
):
    # Construção do dendrograma
    ddata = dendrogram(
        Z,
        no_plot=True
    )
    
    # Limites globais eixo X
    all_x = []

    for xs in ddata['icoord']:
        all_x.extend(xs)

    xmin = min(all_x)
    xmax = max(all_x)

    # Figura Plotly
    fig = go.Figure()

    # Paleta de cores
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
                    width=1.4
                ),
                opacity=0.9,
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
                opacity=0.025,
                line_width=0
            )

    # Linhas dos melhores ks

    if best_ks is not None:
        threshold_colors = [
            '#00CC96',
            '#FFD166',
            '#EF553B',
            '#AB63FA',
            '#19D3F3',
            '#FFA15A'
        ]

        for i, k in enumerate(sorted(best_ks)):
            # cálculo do threshold
            d1 = distances[-(k - 1)]
            d2 = distances[-k]
            threshold = (d1 + d2) / 2

            # linha horizontal
            fig.add_trace(
                go.Scatter(
                    x=[xmin, xmax],
                    y=[threshold, threshold],

                    mode='lines',
                    line=dict(
                        color=threshold_colors[
                            i % len(threshold_colors)
                        ],
                        width=1.4,
                        dash='dash'
                    ),
                    opacity=0.75,
                    name=f'k = {k}',
                    hovertemplate=(
                        f'k = {k}<br>'
                        f'threshold = {threshold:.3f}'
                        '<extra></extra>'
                    )
                )
            )

    # Layout DARK THEME
    fig.update_layout(
        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            font=dict(
                color='white',
                size=12
            )
        ),

        # Título
        title=dict(
            text='Dendrograma',
            x=0.02,
            xanchor='left',
            font=dict(
                size=22,
                color='white'
            )
        ),

        # Tema escuro
        template='plotly_dark',
        paper_bgcolor='#0E1117',
        plot_bgcolor='#161A23',

        height=650,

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