import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster #, dendrogram

# Função auxiliar para padronização dos dados
def standardize_features(df, columns_hide=None):
    df_feat = df.drop(columns=columns_hide)
    scaler = StandardScaler()
    df_scaled = scaler.fit_transform(df_feat)
    return df_scaled

# Função auxiliar para aplicar critério de Kaiser em PCA
def kaiser_criterion(df):
    pca = PCA().fit(df)
    eigenvalues = pca.explained_variance_
    num_components = np.sum(eigenvalues > 1)
    var_comp = pca.explained_variance_ratio_
    var_acumulada = np.sum(var_comp[:num_components])
    return pca, eigenvalues, num_components, var_acumulada

# Função para redução de dimensionalidade com PCA 
def pca_reduction(df, columns_hide=None):
    df_norm = standardize_features(df, columns_hide)
    pca_fit, eigenvalues, num_components, var_acumulada = kaiser_criterion(df_norm)
    pca = PCA(n_components=num_components)
    df_pca = pca.fit_transform(df_norm)   
    return df_pca, pca_fit, eigenvalues, num_components, var_acumulada
    
# Função de retorno do Z para criação do dendrograma hierárquico com Ward
def fit_ward(df_pca):
    Z = linkage(df_pca, method='ward')
    return Z

# Função auxiliar para aplicação da clusterização hierárquica com Ward
def clustering_ward (df, df_pca, k):
    Z = linkage(df_pca, method='ward')
    labels = fcluster(Z, t=k, criterion='maxclust')
    df_clustered = df.copy()
    df_clustered['cluster'] = labels
    return df_clustered, Z
    
# Função auxiliar para aplicação da clusterização com K-Means
def clustering_kmeans(df, df_pca, k):
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(df_pca)
    df_clustered = df.copy()
    df_clustered['cluster'] = labels
    return df_clustered

# Função principal para aplicação da clusterização
def clustering_aplication(df_cluster, algorithm, k, columns_hide=None):

    # Redução de dimensionalidade com PCA e critério de Kaiser
    df_pca, _, _, num_components, var_acumulada = pca_reduction(df_cluster, columns_hide)
    
    # Aplicar clusterização
    Z=None
    
    if algorithm == "ward":
        df_clustered, Z = clustering_ward(df_cluster, df_pca, k)
    else:
        df_clustered = clustering_kmeans(df_cluster, df_pca, k)
    
    return df_clustered, num_components, var_acumulada, Z, df_pca
    