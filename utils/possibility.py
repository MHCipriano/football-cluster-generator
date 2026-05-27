import math
import pandas as pd


def calculate_max_teams(
    df_players,
    cluster_distribution,
    cluster_column='cluster'
):
    possible_teams = []
    
    # Verificar cada cluster
    for cluster, required_qty in cluster_distribution.items():

        if required_qty != 0:
            
            # quantidade disponível
            available_qty = len(
                df_players[
                    df_players[cluster_column] == cluster
                ]
            )

            # quantidade máxima de times
            max_teams_cluster = math.floor(
                available_qty / required_qty
            )

            possible_teams.append(max_teams_cluster)

    # Limitante global
    max_teams = min(possible_teams, default=0)

    return max_teams