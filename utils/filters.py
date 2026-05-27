import streamlit as st
import pandas as pd

from data.leagues import LEAGUES


def filter_players(df):

    # Sidebar
    st.sidebar.subheader("Filtros")

    
    # Idade mínima
    age_range = st.sidebar.slider(
        "Faixa de Idade",
        min_value=int(df["Age"].min()),
        max_value=int(df["Age"].max()),
        value=(int(df["Age"].min()), int(df["Age"].max())),
        step=1
    )

    # Faixa de rating
    rating_range = st.sidebar.slider(
        "Faixa de Rating",
        min_value=df["rating"].min(),
        max_value=df["rating"].max(),
        value=(df["rating"].min(), df["rating"].max()),
        step=0.1
    )

    # Seleção de ligas
    st.sidebar.subheader("Ligas")

    selected_leagues = []

    for league in LEAGUES.keys():

        checked = st.sidebar.checkbox(
            league,
            value=True
        )

        if checked:
            selected_leagues.append(league)
    
    # Obter team_ids permitidos
    allowed_teams = []

    for league in selected_leagues:
        allowed_teams.extend(
            LEAGUES[league]
        )

    # Aplicar filtros
    df_filtrado = df[
        (df["Age"] >= age_range[0])
        &
        (df["Age"] <= age_range[1])
        &
        (df["rating"] >= rating_range[0])
        &
        (df["rating"] <= rating_range[1])
        &
        (df["team id"].isin(allowed_teams))
    ]


    return df_filtrado