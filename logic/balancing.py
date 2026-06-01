# algoritmo inicial de balanceamento
import random
import pandas as pd
import numpy as np

# Função auxiliar - Divide um dataframe em faixas de tamanho semelhante
def split_equal_chunks(df, n_chunks=11):
    return np.array_split(df, n_chunks)

# Função principal
def generate_balanced_teams(
    df_players,
    n_teams,
    cluster_distribution,
    rating_column="rating",
    cluster_column="cluster",
    player_id_column="player id",
    random_state=None
):
    # Seed
    if random_state is not None:
        random.seed(random_state)
        np.random.seed(random_state)

    # Validar soma
    total_players = sum(cluster_distribution.values())

    if total_players != 11:
        raise ValueError(
            "A soma da distribuição de clusters deve ser 11."
        )

    # Separar jogadores por cluster
    cluster_groups = {}

    for cluster in cluster_distribution.keys():

        subset = (
            df_players[
                df_players[cluster_column] == cluster
            ]
            .sort_values(rating_column, ascending=False)
            .reset_index(drop=True)
        )

        if subset.empty:
            raise ValueError(
                f"Cluster {cluster} não possui jogadores disponíveis."
            )

        cluster_groups[cluster] = split_equal_chunks(
            subset,
            n_chunks=11
        )

    # Controle de jogadores já utilizados
    used_players = set()

    # Resultado final
    teams = {}

    # Gerar times
    for team_idx in range(n_teams):

        team_players = []

        # Ordem aleatória dos extratos (1 a 11)
        strata_order = list(range(11))
        random.shuffle(strata_order)

        strata_pointer = 0

        # Para cada cluster
        for cluster, qty in cluster_distribution.items():

            cluster_chunks = cluster_groups[cluster]

            # Selecionar quantidade necessária
            for _ in range(qty):

                selected_player = None
                attempts = 0

                while selected_player is None:

                    # evita loop infinito
                    attempts += 1

                    if attempts > 100:
                        raise ValueError(
                            "Não foi possível gerar times sem repetir jogadores."
                        )

                    # Escolher estrato
                    stratum_idx = strata_order[
                        strata_pointer % 11
                    ]

                    strata_pointer += 1

                    stratum = cluster_chunks[stratum_idx]

                    # Caso estrato vazio
                    if len(stratum) == 0:
                        continue

                    # Escolher jogador aleatório
                    candidate = stratum.sample(1).iloc[0]

                    candidate_id = candidate[player_id_column]

                    # Verificar repetição
                    if candidate_id in used_players:
                        continue

                    selected_player = candidate.copy()
                    
                    selected_player['stratum'] = stratum_idx + 1 # para referência futura

                    used_players.add(candidate_id)

                team_players.append(selected_player)

        # Criar dataframe do time
        team_df = pd.DataFrame(team_players)

        # ordenar por cluster
        team_df = team_df.sort_values(
            cluster_column
        ).reset_index(drop=True)

        teams[f'Equipe Balanceada {team_idx + 1}'] = team_df

    return teams    