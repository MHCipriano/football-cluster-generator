import numpy as np
import streamlit as st
import plotly.graph_objects as go


def plot_cumulative_variance(pca, kaiser_components, kaiser_variance):

    # Variância acumulada
    cumulative_variance = np.cumsum(
        pca.explained_variance_ratio_
    )

    # Eixo X
    x_values = list(
        range(
            1,
            len(cumulative_variance) + 1
        )
    )

    # Figura
    fig = go.Figure()

    # Curva principal
    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=cumulative_variance,

            mode='lines+markers',
            name='Variância Acumulada',
            line=dict(
                color='#19D3F3',
                width=3
            ),
            marker=dict(
                size=7,
                color='#19D3F3'
            ),
            hovertemplate=(
                '<b>Componente %{x}</b><br>'
                'Variância: %{y:.2%}'
                '<extra></extra>'
            )
        )
    )

    # Linha vertical Kaiser
    fig.add_vline(

        x=kaiser_components,
        line_dash='dash',
        line_color='#EF553B',
        line_width=2,
        annotation_text=(
            f'Kaiser ({kaiser_components} comps)'
        ),
        annotation_position='top left',
        annotation_font=dict(
            color='white',
            size=12
        )
    )

    # Linha horizontal variância Kaiser
    fig.add_hline(
        y=kaiser_variance,
        line_dash='dash',
        line_color='#00CC96',
        line_width=2,
        annotation_text=(
            f'Variância: {kaiser_variance:.2%}'
        ),
        annotation_position='bottom right',
        annotation_font=dict(
            color='white',
            size=12
        )
    )

    # Destaque do ponto Kaiser
    fig.add_trace(
        go.Scatter(
            x=[kaiser_components],
            y=[kaiser_variance],

            mode='markers',
            name='Ponto Kaiser',
            marker=dict(
                size=12,
                color='#FFD166',
                line=dict(
                    color='white',
                    width=2
                )
            ),

            hovertemplate=(
                '<b>Kaiser</b><br>'
                'Componentes: %{x}<br>'
                'Variância: %{y:.2%}'
                '<extra></extra>'
            )
        )
    )

    # Layout DARK THEME
    fig.update_layout(

        title=dict(
            text='Variância Acumulada com Ponto Kaiser',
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

        height=600,


        # Margens
        margin=dict(
            l=50,
            r=40,
            t=70,
            b=50
        ),

        # Legenda
        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            font=dict(
                color='white',
                size=13
            )
        ),

        # Eixo X
        xaxis=dict(
            title=dict(
                text='Número de Componentes',
                font=dict(
                    color='white'
                )
            ),

            tickmode='linear',
            dtick=10,
            tickangle=0,
            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray',
                size=11
            )
        ),

        # Eixo Y
        yaxis=dict(
            title=dict(
                text='Variância Retida',
                font=dict(
                    color='white'
                )
            ),

            tickformat='.0%',
            range=[0.2, 1.02],     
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