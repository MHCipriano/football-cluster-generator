import streamlit as st
import plotly.graph_objects as go
import plotly.express as px


def plot_metric_analysis(

    results_df,
    metric,
    threshold,
    algorithm="ward"
):

    if algorithm == "ward":
        algorithm_name = "Hierárquico com Ward"
    else:
        algorithm_name = "K-Means"

    # Configurações por métrica

    if metric == "bouldin":
        metric_label = "DBI"
        title_metric = "Índice de Davies-Bouldin"
        highlight_color = "#00CC96"
        better_region = "lower"

    else:
        metric_label = "Silhouette Score"
        title_metric = "Coeficiente de Silhueta"
        highlight_color = "#FFD166"
        better_region = "upper"

    # Figura
    fig = go.Figure()

    # Paleta de cores
    variances = sorted(
        results_df["variance"].unique()
    )

    colors = px.colors.qualitative.Set2

    # Região de melhores resultados
    if better_region == "lower":

        fig.add_hrect(
            y0=results_df[metric].min(),
            y1=threshold,

            fillcolor=highlight_color,
            opacity=0.12,
            line_width=0,
            annotation_text="Melhores índices",
            annotation_position="top left",
            annotation_font=dict(
                color="white",
                size=12
            )
        )

    else:

        fig.add_hrect(
            y0=threshold,
            y1=results_df[metric].max(),

            fillcolor=highlight_color,
            opacity=0.12,
            line_width=0,
            annotation_text="Melhores índices",
            annotation_position="bottom left",
            annotation_font=dict(
                color="white",
                size=12
            )
        )

    # Curvas por variância
    for i, variance in enumerate(variances):

        subset = results_df[
            results_df["variance"] == variance
        ]

        fig.add_trace(
            go.Scatter(
                x=subset["k"],
                y=subset[metric],

                mode='lines+markers',
                name=f'Var {variance:.2%}',
                line=dict(
                    width=3,
                    color=colors[i % len(colors)]
                ),
                marker=dict(
                    size=8
                ),
                hovertemplate=(
                    '<b>k=%{x}</b><br>'
                    f'{title_metric}=%{{y:.3f}}'
                    '<extra></extra>'
                )
            )
        )

    # Linha threshold
    fig.add_hline(
        y=threshold,
        line_dash='dash',
        line_color=highlight_color,
        line_width=2,
    )

    # Layout DARK THEME
    fig.update_layout(

        title=dict(
            text=(
                f'{title_metric} por K '
                f'(Algoritmo {algorithm_name})'
            ),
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
                text='Número de Clusters (k)',
                font=dict(
                    color='white'
                )
            ),

            tickmode='linear',
            dtick=1,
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
                text=metric_label,
                font=dict(
                    color='white'
                )
            ),

            gridcolor='rgba(255,255,255,0.08)',
            griddash='dot',
            zeroline=False,
            tickfont=dict(
                color='lightgray',
                size=11
            )
        ),

        # Hover
        hoverlabel=dict(
            bgcolor='#222831',
            font_size=13,
            font_color='white'
        )
    )

    # Renderização
    st.plotly_chart(
        fig,
        width='stretch'
    )