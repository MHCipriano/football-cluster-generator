import streamlit as st
import pandas as pd

from data.profiles import PROFILES
from data.formations import FORMATIONS
from utils.selector import select_cluster_method
from utils.filters import filter_players
from utils.possibility import calculate_max_teams
from logic.balancing import generate_balanced_teams

# configuração da página
st.set_page_config(
    page_title="Montagem de Equipes Balanceadas",
    layout="wide"
)

st.title("Montagem de Equipes Balanceadas")

# Seleção de método de clusterização
k, algorithm, cluster_method = select_cluster_method(page=3)

# carregar base de dados
df = pd.read_csv("data/bigFive2425_cut450_var75.csv")

# renomear cluster selecionado
df = df.rename(columns={cluster_method: "cluster"})

# colunas para exibição
key_columns = ['player','team','Age','Pos', 'rating', 'cluster']
key_columns_minor = ['player', 'rating', 'cluster']

#aplicar filtros
df_filtrado = filter_players(df)
st.sidebar.info(f"{len(df_filtrado)} jogadores disponíveis")
    
# Área de exibição de resultados
# Formação utilizada
formation_data = FORMATIONS[cluster_method]
profile_data = PROFILES[cluster_method]

formation_df = pd.DataFrame({
    "Cluster": formation_data.keys(),
    "Perfil": [profile_data[c] for c in formation_data.keys()],
    "Qtd. Jogadores": formation_data.values()
})

# Verificar possibilidade de formação de times balanceados
qtd_times_possiveis = calculate_max_teams(df_filtrado, FORMATIONS[cluster_method])

aba1, aba2 = st.tabs(["Definir parâmetros para geração", "Visualizar equipes geradas"])

with aba1:
    # Layout em colunas
    col1, col2 = st.columns([1.5, 2.5])

    # Formação padrão
    with col1:

        st.subheader("Formação Base")

        st.dataframe(
            formation_df,
            width='stretch',
            hide_index=True
        )
        
    # Tabela principal
    with col2:

        st.subheader("Jogadores Disponíveis (exemplos)")

        st.dataframe(
            df_filtrado[key_columns].sample(k),
            width='stretch',
            hide_index=True
        )

    if qtd_times_possiveis == 0:
        st.warning("Nenhuma equipe balanceada pode ser formada "
                "com a disponibilidade atual de jogadores.")
        st.stop()
        
    st.info(f"Para essa formação, a disponibilidade atual de jogadores permite "
            f"montar até {qtd_times_possiveis} equipe(s) balanceada(s).")

    col3, col4 = st.columns([1, 9])

    # Gerar times
    with col3:
        n_teams = st.number_input(
                "Número de times",
                min_value=1,
                max_value=100,#qtd_times_possiveis,
                value=1,
                step=1
            )

    # Confere se o botão deve ser habilitado
    generate_button = st.button(
            "Montar Equipes",
            disabled= n_teams > qtd_times_possiveis)

    # Acionamento do botão gerar times
    if generate_button:
        
        # validação de segurança (caso o botão seja habilitado indevidamente)
        if n_teams > qtd_times_possiveis:
            st.warning("Não é possível gerar a quantidade de equipe(s) solicitada "
                    "com a disponibilidade atual de jogadores.")
            st.stop()
        else:
            st.success(f"{n_teams} equipe(s) geradas com sucesso!")   
        
        #função de geração de times balanceados
        teams = generate_balanced_teams(df_filtrado, n_teams,FORMATIONS[cluster_method])

        with aba2:
            # Layout em colunas
            cols_por_linha = 2
            cols = st.columns(cols_por_linha)
                
            # Exibição das equipes balanceadas
            for i, (name, team) in enumerate(teams.items()):
                
                col_atual = cols[i % cols_por_linha]
                
                with col_atual:
                    
                    table_height = min((len(team) * 35) + 38, 500)
                    
                    st.subheader(name)    
                    st.dataframe(
                        team[key_columns + ['stratum']],
                        width='stretch',
                        height=table_height,
                        hide_index=True
                    )
        