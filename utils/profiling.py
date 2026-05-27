
# Função para criar perfis de clusters com base nas posições dominantes
def cluster_profiler(table):

    profiles = {}   

    for c in table.index:

        # linha do cluster
        subset = table.loc[c]

        # ordenar posições pela porcentagem
        ordered = subset.sort_values(
            ascending=False
        )

        # posição dominante
        top1_pos = ordered.index[0]
        #top1_value = ordered.iloc[0]

        # segunda posição
        top2_pos = ordered.index[1]
        #top2_value = ordered.iloc[1]

        # Regras de perfil
        if top1_pos == "GK":
            profile = "Goleiros"

        elif top1_pos == "DF":
            profile = "Defensores"

        elif top1_pos == "MF":
            
            if top2_pos == "DF,MF":
                profile = "Meias equilibrados"
            
            elif top2_pos == "DF":
                profile = "Volantes"
                
            elif top2_pos == "FW,MF":
                profile = "Meias criativos"
            
            elif top2_pos == "FW":
                profile = "Meias ofensivos"
            
            else:
                profile = "Meias de construção"
        
        elif top1_pos == "FW":
            
            if top2_pos == "FW,MF":
                profile = "Atacantes finalizadores e de profundidade"
            else:
                profile = "Atacantes associativos e de criação"
        
        elif top1_pos == "DF,MF":
            profile = "Volantes e meias equilibrados"
            
        elif top1_pos == "FW,MF":
            profile = "Meias ofensivos e atacantes de profundidade"
            
        else:
            profile = f"Perfil híbrido: {top1_pos} / {top2_pos}"
            
        profiles[c] = profile
        
    return profiles