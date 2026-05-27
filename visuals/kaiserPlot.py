import streamlit as st
import plotly.graph_objects as go


def plot_kaiser_scree(
    autovalores,
    n_components
):

    # Eixo X
    x_values = list(
        range(
            1,
            len(autovalores) + 1
        )
    )

    # Figura
    fig = go.Figure()

    # Linha principal dos autovalores
    fig.add_trace(
        go.Scatter(

            x=x_values,
            y=autovalores,

            mode='lines+markers',
            name='Autovalores',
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
                'Autovalor: %{y:.3f}'
                '<extra></extra>'
            )
        )
    )

    # Linha horizontal Kaiser
    fig.add_hline(

        y=1,
        line_dash='dash',
        line_color='#EF553B',
        line_width=2,
        annotation_text='Critério de Kaiser (λ = 1)',
        annotation_position='top right',
        annotation_font=dict(
            color='white',
            size=12
        )
    )

    # Linha vertical componentes escolhidos
    fig.add_vline(

        x=n_components,
        line_dash='dash',
        line_color='#00CC96',
        line_width=2,
        annotation_text=(
            f'{n_components} componentes'
        ),
        annotation_position='top left',
        annotation_font=dict(
            color='white',
            size=12
        )
    )

    # Layout DARK THEME
    fig.update_layout(

        title=dict(

            text='Scree Plot - Critério de Kaiser',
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
                text='Componentes Principais',
                font=dict(
                    color='white'
                )
            ),

            range=[4, 30],
            tickmode='linear',
            dtick=1,
            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray'
            )
        ),

        # Eixo Y
        yaxis=dict(

            title=dict(
                text='Autovalor',
                font=dict(
                    color='white'
                )
            ),

            range=[0, 5],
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