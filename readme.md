# Football Cluster Generator

Sistema interativo para geração de equipes de futebol baseado em clusters de jogadores utilizando PCA, clusterização e lógica algorítmica customizada.

---

# Objetivo

O projeto permite:

- visualizar clusters de jogadores
- aplicar filtros personalizados
- gerar equipes aleatórias balanceadas
- controlar composição por clusters
- explorar métricas analíticas
- comparar formações

---

# Tecnologias utilizadas

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Matplotlib
- Seaborn
- SciPy

---

# Estrutura do projeto

```text
football-cluster-generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── bigFive2425_cut450_var75.csv
│   ├── bigFive2425_sofascore_norm113.csv
│   ├── constants.py
|   ├── formations.py
|   ├── leagues.py
|   └── profiles.py
│
├── logic/
│   ├── analysing.py
│   ├── balancing.py
│   └── clustering.py
│
├── visuals/
│   ├── clusterResults.py
│   ├── dendrogram.py
│   ├── kaiserPlot.py
│   ├── metricsPlot.py
│   ├── pcaPlot.py
│   ├── scatterPlot2D.py
│   ├── scatterPlot3D.py
│   └── simpleDendrogram.py
│
├── utils/
│   ├── filters.py
|   ├── possibility.py
|   ├── profiling.py
│   └── selector.py
│
└── pages/
    ├── 1_Análise_dos_Algoritmos_de_Agrupamento.py
    ├── 2_Gerador_de_Agrupamentos.py
    └── 3_Montador_de_Equipes_Balanceadas.py
```

---

# Instalação

## 1. Clone o repositório

```bash
git clone https://github.com/MHCipriano/football-cluster-generator.git
```

---

## 2. Entre na pasta do projeto

```bash
cd football-cluster-generator
```

---

## 3. Crie o ambiente virtual

### Linux / WSL

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

## 4. Atualize o pip

```bash
pip install --upgrade pip setuptools wheel
```

---

## 5. Instale as dependências

```bash
pip install -r requirements.txt
```

---

# Executando o sistema

Execute:

```bash
streamlit run app.py
```

O navegador abrirá automaticamente em:

```text
http://localhost:8501
```

---

# Funcionalidades previstas

## MVP inicial

- leitura de CSV
- visualização de clusters
- filtros de jogadores
- geração aleatória de equipes

---

## Futuras implementações

- balanceamento avançado
- quotas por cluster
- múltiplos algoritmos de seleção
- métricas de equilíbrio
- gráficos interativos
- exportação de resultados
- persistência em banco de dados
- análise de perfis por IA

---

# Pipeline analítico

O projeto utiliza:

- PCA
- variância acumulada
- critério de kaiser
- índice de davies-bouldin
- silhouette score
- clustering hierárquico
- K-Means

---

# Ideia geral do sistema

Cada equipe gerada seguirá regras como:

- número de representantes por cluster
- critérios de equilíbrio
- filtros configuráveis
- seleção probabilística controlada

---

# Status do projeto

Em desenvolvimento

---

# Autor

Marcello Cipriano
