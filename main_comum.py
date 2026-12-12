import collections
from itertools import combinations
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd


# ============================================================
# LISTA DE TODOS OS ARQUIVOS A SEREM LIDOS
# ============================================================

arquivos = [
    #2023
    "regional-br-weekly-2023-01-05.csv",
    "regional-br-weekly-2023-01-12.csv",
    "regional-br-weekly-2023-01-19.csv",
    "regional-br-weekly-2023-01-26.csv",
    "regional-br-weekly-2023-02-02.csv",
    "regional-br-weekly-2023-02-09.csv",
    "regional-br-weekly-2023-02-16.csv",
    "regional-br-weekly-2023-02-23.csv",
    "regional-br-weekly-2023-03-02.csv",
    "regional-br-weekly-2023-03-09.csv",
    "regional-br-weekly-2023-03-16.csv",
    "regional-br-weekly-2023-03-23.csv",
    "regional-br-weekly-2023-03-30.csv",
    "regional-br-weekly-2023-04-06.csv",
    "regional-br-weekly-2023-04-13.csv",
    "regional-br-weekly-2023-04-20.csv",
    "regional-br-weekly-2023-04-27.csv",
    "regional-br-weekly-2023-05-04.csv",
    "regional-br-weekly-2023-05-11.csv",
    "regional-br-weekly-2023-05-18.csv",
    "regional-br-weekly-2023-05-25.csv",
    "regional-br-weekly-2023-06-01.csv",
    "regional-br-weekly-2023-06-08.csv",
    "regional-br-weekly-2023-06-15.csv",
    "regional-br-weekly-2023-06-22.csv",
    "regional-br-weekly-2023-06-29.csv",
    "regional-br-weekly-2023-07-06.csv",
    "regional-br-weekly-2023-07-13.csv",
    "regional-br-weekly-2023-07-20.csv",
    "regional-br-weekly-2023-07-27.csv",
    "regional-br-weekly-2023-08-03.csv",
    "regional-br-weekly-2023-08-10.csv",
    "regional-br-weekly-2023-08-17.csv",
    "regional-br-weekly-2023-08-24.csv",
    "regional-br-weekly-2023-08-31.csv",
    "regional-br-weekly-2023-09-07.csv",
    "regional-br-weekly-2023-09-14.csv",
    "regional-br-weekly-2023-09-21.csv",
    "regional-br-weekly-2023-09-28.csv",
    "regional-br-weekly-2023-10-05.csv",
    "regional-br-weekly-2023-10-12.csv",
    "regional-br-weekly-2023-10-19.csv",
    "regional-br-weekly-2023-10-26.csv",
    "regional-br-weekly-2023-11-02.csv",
    "regional-br-weekly-2023-11-09.csv",
    "regional-br-weekly-2023-11-16.csv",
    "regional-br-weekly-2023-11-23.csv",
    "regional-br-weekly-2023-11-30.csv",
    "regional-br-weekly-2023-12-07.csv",
    "regional-br-weekly-2023-12-14.csv",
    "regional-br-weekly-2023-12-21.csv",
    "regional-br-weekly-2023-12-28.csv",
    # 2024
    "regional-br-weekly-2024-01-04.csv",
    "regional-br-weekly-2024-01-11.csv",
    "regional-br-weekly-2024-01-18.csv",
    "regional-br-weekly-2024-01-25.csv",
    "regional-br-weekly-2024-02-01.csv",
    "regional-br-weekly-2024-02-08.csv",
    "regional-br-weekly-2024-02-15.csv",
    "regional-br-weekly-2024-02-22.csv",
    "regional-br-weekly-2024-02-29.csv",
    "regional-br-weekly-2024-03-07.csv",
    "regional-br-weekly-2024-03-14.csv",
    "regional-br-weekly-2024-03-21.csv",
    "regional-br-weekly-2024-03-28.csv",
    "regional-br-weekly-2024-04-04.csv",
    "regional-br-weekly-2024-04-11.csv",
    "regional-br-weekly-2024-04-18.csv",
    "regional-br-weekly-2024-04-25.csv",
    "regional-br-weekly-2024-05-02.csv",
    "regional-br-weekly-2024-05-09.csv",
    "regional-br-weekly-2024-05-16.csv",
    "regional-br-weekly-2024-05-23.csv",
    "regional-br-weekly-2024-05-30.csv",
    "regional-br-weekly-2024-06-06.csv",
    "regional-br-weekly-2024-06-13.csv",
    "regional-br-weekly-2024-06-20.csv",
    "regional-br-weekly-2024-06-27.csv",
    "regional-br-weekly-2024-07-04.csv",
    "regional-br-weekly-2024-07-11.csv",
    "regional-br-weekly-2024-07-18.csv",
    "regional-br-weekly-2024-07-25.csv",
    "regional-br-weekly-2024-08-01.csv",
    "regional-br-weekly-2024-08-08.csv",
    "regional-br-weekly-2024-08-15.csv",
    "regional-br-weekly-2024-08-22.csv",
    "regional-br-weekly-2024-08-29.csv",
    "regional-br-weekly-2024-09-05.csv",
    "regional-br-weekly-2024-09-12.csv",
    "regional-br-weekly-2024-09-19.csv",
    "regional-br-weekly-2024-09-26.csv",
    "regional-br-weekly-2024-10-03.csv",
    "regional-br-weekly-2024-10-10.csv",
    "regional-br-weekly-2024-10-17.csv",
    "regional-br-weekly-2024-10-24.csv",
    "regional-br-weekly-2024-10-31.csv",
    "regional-br-weekly-2024-11-07.csv",
    "regional-br-weekly-2024-11-14.csv",
    "regional-br-weekly-2024-11-21.csv",
    "regional-br-weekly-2024-11-28.csv",
    "regional-br-weekly-2024-12-05.csv",
    "regional-br-weekly-2024-12-12.csv",
    "regional-br-weekly-2024-12-19.csv",
    "regional-br-weekly-2024-12-26.csv",
    # 2025
    "regional-br-weekly-2025-01-02.csv",
    "regional-br-weekly-2025-01-09.csv",
    "regional-br-weekly-2025-01-16.csv",
    "regional-br-weekly-2025-01-23.csv",
    "regional-br-weekly-2025-01-30.csv",
    "regional-br-weekly-2025-02-06.csv",
    "regional-br-weekly-2025-02-13.csv",
    "regional-br-weekly-2025-02-20.csv",
    "regional-br-weekly-2025-02-27.csv",
    "regional-br-weekly-2025-03-06.csv",
    "regional-br-weekly-2025-03-13.csv",
    "regional-br-weekly-2025-03-20.csv",
    "regional-br-weekly-2025-03-27.csv",
    "regional-br-weekly-2025-04-03.csv",
    "regional-br-weekly-2025-04-10.csv",
    "regional-br-weekly-2025-04-17.csv",
    "regional-br-weekly-2025-04-24.csv",
    "regional-br-weekly-2025-05-01.csv",
    "regional-br-weekly-2025-05-08.csv",
    "regional-br-weekly-2025-05-15.csv",
    "regional-br-weekly-2025-05-22.csv",
    "regional-br-weekly-2025-05-29.csv",
    "regional-br-weekly-2025-06-05.csv",
    "regional-br-weekly-2025-06-12.csv",
    "regional-br-weekly-2025-06-19.csv",
    "regional-br-weekly-2025-06-26.csv",
    "regional-br-weekly-2025-07-03.csv",
    "regional-br-weekly-2025-07-10.csv",
    "regional-br-weekly-2025-07-17.csv",
    "regional-br-weekly-2025-07-24.csv",
    "regional-br-weekly-2025-07-31.csv",
    "regional-br-weekly-2025-08-07.csv",
    "regional-br-weekly-2025-08-14.csv",
    "regional-br-weekly-2025-08-21.csv",
    "regional-br-weekly-2025-08-28.csv",
    "regional-br-weekly-2025-09-04.csv",
    "regional-br-weekly-2025-09-11.csv",
    "regional-br-weekly-2025-09-18.csv",
    "regional-br-weekly-2025-09-25.csv",
    "regional-br-weekly-2025-10-02.csv",
    "regional-br-weekly-2025-10-09.csv",
    "regional-br-weekly-2025-10-16.csv",
    "regional-br-weekly-2025-10-23.csv",
    "regional-br-weekly-2025-10-30.csv",
    "regional-br-weekly-2025-11-06.csv",
    "regional-br-weekly-2025-11-13.csv",
    "regional-br-weekly-2025-11-20.csv",
    "regional-br-weekly-2025-11-27.csv",
    "regional-br-weekly-2025-12-04.csv",
    "regional-br-weekly-2025-12-11.csv",
    "regional-br-weekly-2025-12-18.csv",
    "regional-br-weekly-2025-12-25.csv",
    # 2026
    "regional-br-weekly-2026-01-01.csv",
    "regional-br-weekly-2026-01-08.csv",
    "regional-br-weekly-2026-01-15.csv",
    "regional-br-weekly-2026-01-22.csv",
    "regional-br-weekly-2026-01-29.csv",
    "regional-br-weekly-2026-02-05.csv",
    "regional-br-weekly-2026-02-12.csv",
    "regional-br-weekly-2026-02-19.csv",
    "regional-br-weekly-2026-02-26.csv",
    "regional-br-weekly-2026-03-05.csv",
    "regional-br-weekly-2026-03-12.csv",
    "regional-br-weekly-2026-03-19.csv",
    "regional-br-weekly-2026-03-26.csv",
    "regional-br-weekly-2026-04-02.csv",
    "regional-br-weekly-2026-04-09.csv",
    "regional-br-weekly-2026-04-16.csv",
    "regional-br-weekly-2026-04-23.csv",
    "regional-br-weekly-2026-04-30.csv",
    "regional-br-weekly-2026-05-07.csv",
    "regional-br-weekly-2026-05-14.csv",
    "regional-br-weekly-2026-05-21.csv",
    "regional-br-weekly-2026-05-28.csv",
    "regional-br-weekly-2026-06-04.csv",
    "regional-br-weekly-2026-06-11.csv",
    "regional-br-weekly-2026-06-18.csv",
    "regional-br-weekly-2026-06-25.csv",
    "regional-br-weekly-2026-07-02.csv",
    "regional-br-weekly-2026-07-09.csv",
    "regional-br-weekly-2026-07-16.csv",
    "regional-br-weekly-2026-07-23.csv",
    "regional-br-weekly-2026-07-30.csv",
    "regional-br-weekly-2026-08-06.csv",
    "regional-br-weekly-2026-08-13.csv",
    "regional-br-weekly-2026-08-20.csv",
    "regional-br-weekly-2026-08-27.csv",
    "regional-br-weekly-2026-09-03.csv",
    "regional-br-weekly-2026-09-10.csv",
    "regional-br-weekly-2026-09-17.csv",
    "regional-br-weekly-2026-09-24.csv",
    "regional-br-weekly-2026-10-01.csv",
    "regional-br-weekly-2026-10-08.csv",
    "regional-br-weekly-2026-10-15.csv",
    "regional-br-weekly-2026-10-22.csv",
    "regional-br-weekly-2026-10-29.csv",
    "regional-br-weekly-2026-11-05.csv",
    "regional-br-weekly-2026-11-12.csv",
    "regional-br-weekly-2026-11-19.csv",
    "regional-br-weekly-2026-11-26.csv",
    "regional-br-weekly-2026-12-03.csv"
]

def plot_grafo_geral(G, apenas_conectados=True, mostrar_rotulos=True, top_n_rotulos=35):
    if apenas_conectados:
        nos = [v for v in G.nodes() if G.degree(v) > 0]
        G_plot = G.subgraph(nos).copy()
    else:
        G_plot = G

    plt.figure(figsize=(20, 16))

    # Layout baseado em força (aumentei k para 0.55 e iterations para 100 para espalhar mais os nós)
    pos = nx.spring_layout(G_plot, k=0.55, iterations=100, seed=42)

    # Identifica os graus e define quem são os hubs
    graus = dict(G_plot.degree())
    top_hubs = set(sorted(graus, key=graus.get, reverse=True)[:top_n_rotulos])

    # Separa nós comuns e hubs para desenhar em camadas diferentes
    nos_comuns = [v for v in G_plot.nodes() if v not in top_hubs]
    nos_hubs = list(top_hubs)

    # Arestas bem sutis para não formar uma mancha cinza no meio
    nx.draw_networkx_edges(
        G_plot,
        pos,
        alpha=0.16,
        width=0.7,
        edge_color="#555555",
    )

    # 1. Nós comuns (menores e mais transparentes)
    nx.draw_networkx_nodes(
        G_plot,
        pos,
        nodelist=nos_comuns,
        node_size=[25 + 6 * graus[v] for v in nos_comuns],
        node_color="steelblue",
        alpha=0.55,
    )

    # 2. Nós Hubs (maiores, em destaque e com borda branca)
    nx.draw_networkx_nodes(
        G_plot,
        pos,
        nodelist=nos_hubs,
        node_size=[140 + 18 * graus[v] for v in nos_hubs],
        node_color="#d9534f",  # Vermelho suave para destacar os hubs
        edgecolors="white",
        linewidths=1.2,
        alpha=0.95,
    )

    # Rótulos APENAS dos artistas hubs com fundo branco para leitura limpa
    if mostrar_rotulos:
        rotulos_hubs = {v: v for v in nos_hubs}
        nx.draw_networkx_labels(
            G_plot,
            pos,
            labels=rotulos_hubs,
            font_size=9,
            font_weight="bold",
            bbox=dict(
                boxstyle="round,pad=0.2",
                facecolor="white",
                edgecolor="none",
                alpha=0.75
            )
        )

    plt.title(f"Rede Geral de Colaboração (Top {top_n_rotulos} Hubs)", fontsize=16)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig("rede_geral_hubs.png", dpi=300, bbox_inches="tight")  # Salva em alta resolução
    plt.show()


def analisar_agrupamento(G, considerar_pesos=False, top_n=15):
    """
    Calcula métricas de coeficiente de agrupamento para a rede de artistas.
    """
    # Filtra apenas artistas que têm pelo menos 1 colaboração (grau > 0)
    nos_conectados = [v for v in G.nodes() if G.degree(v) > 0]
    G_conectado = G.subgraph(nos_conectados).copy()
    
    # Define o parâmetro de peso (mude para 'weight' se suas arestas tiverem peso)
    peso = 'weight' if considerar_pesos else None

    # 1. Métricas Globais
    coef_medio_geral = nx.average_clustering(G, weight=peso)
    coef_medio_conectados = nx.average_clustering(G_conectado, weight=peso)
    transitividade = nx.transitivity(G)

    print("=== MÉTRICAS GLOBAIS DE AGRUPAMENTO ===")
    print(f"Total de artistas na rede: {G.number_of_nodes()} (Conectados: {G_conectado.number_of_nodes()})")
    print(f"Coeficiente Médio (Todos os nós): {coef_medio_geral:.4f}")
    print(f"Coeficiente Médio (Apenas conectados): {coef_medio_conectados:.4f}")
    print(f"Transitividade Global da Rede: {transitividade:.4f}\n")

    # 2. Coeficiente Local por Artista (apenas conectados)
    coef_local = nx.clustering(G_conectado, weight=peso)
    graus = dict(G_conectado.degree())

    # Monta um DataFrame para facilitar a visualização e ordenação
    df_agrupamento = pd.DataFrame({
        'Artista': list(coef_local.keys()),
        'Grau_Colaboracoes': [graus[n] for n in coef_local.keys()],
        'Coef_Agrupamento': list(coef_local.values())
    })

    # Ordena pelos maiores coeficientes (desempatando pelo maior número de colaborações)
    df_top = df_agrupamento.sort_values(
        by=['Coef_Agrupamento', 'Grau_Colaboracoes'], 
        ascending=[False, False]
    )

    print(f"=== TOP {top_n} ARTISTAS POR COEFICIENTE DE AGRUPAMENTO ===")
    print(df_top.head(top_n).to_string(index=False))

    return df_agrupamento

# ============================================================
# FUNÇÕES DE ANÁLISE E PLOTAGEM
# ============================================================

def plot_comunidades_por_genero(G, partition, grau_minimo_hub=30):
    nos_conectados = [v for v in G.nodes() if G.degree(v) > 0]
    G_filtrado = G.subgraph(nos_conectados).copy()

    plt.figure(figsize=(20, 16))

    # 1. Agrupar nós por gênero
    generos_dict = collections.defaultdict(list)
    for node in G_filtrado.nodes():
        gen = partition.get(node, "Outros")
        generos_dict[gen].append(node)

    # Ordenar gêneros do maior para o menor para melhor distribuição visual
    generos_ordenados = sorted(
        generos_dict.keys(),
        key=lambda g: len(generos_dict[g]),
        reverse=True,
    )

    # 2. Posicionar os centros de cada gênero em um círculo principal
    n_generos = len(generos_ordenados)
    angulos_generos = np.linspace(0, 2 * np.pi, n_generos, endpoint=False)
    raio_cluster = 38.0  # Aumentado (de 15.0) para os círculos dos gêneros não se sobreporem

    centros_genero = {}
    for i, genero in enumerate(generos_ordenados):
        cx = raio_cluster * np.cos(angulos_generos[i])
        cy = raio_cluster * np.sin(angulos_generos[i])
        centros_genero[genero] = (cx, cy)

    # 3. Distribuir os artistas ao redor do centróide do seu gênero
    pos = {}
    for genero, artistas in generos_dict.items():
        cx, cy = centros_genero[genero]
        n_artistas = len(artistas)

        if n_artistas == 1:
            pos[artistas[0]] = (cx, cy)
        else:
            # Disposição circular local para os artistas daquele gênero
            raio_local = max(1.5, np.sqrt(n_artistas) * 0.8)
            angulos_locais = np.linspace(0, 2 * np.pi, n_artistas, endpoint=False)
            for j, artista in enumerate(sorted(artistas)):
                ax_pos = cx + raio_local * np.cos(angulos_locais[j])
                ay_pos = cy + raio_local * np.sin(angulos_locais[j])
                pos[artista] = (ax_pos, ay_pos)

    # 4. Desenhar os círculos de fundo para destacar cada gênero/comunidade
    ax = plt.gca()
    for genero, (cx, cy) in centros_genero.items():
        tamanho_comunidade = len(generos_dict[genero])
        raio_circulo = max(2.2, np.sqrt(tamanho_comunidade) * 0.9)

        circulo = plt.Circle(
            (cx, cy),
            raio_circulo,
            alpha=0.12,
            color="gray",
            linestyle="--",
            linewidth=1.7,
        )
        ax.add_patch(circulo)

        """
        # Rótulo do Gênero no centro do cluster
        ax.text(
            cx,
            cy + raio_circulo + 0.5,
            f"{genero}\n({tamanho_comunidade} artistas)",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                alpha=0.8,
                edgecolor="gray",
            ),
        )
        """

    # Graus para definir o tamanho dos nós (escala mais contida para não cobrir vizinhos)
    graus = dict(G_filtrado.degree())
    tamanho_nos = [40 + 8 * graus[v] for v in G_filtrado.nodes()]

    # Mapear cores para cada gênero
    comunidade_id = {g: i for i, g in enumerate(generos_ordenados)}
    cores = [comunidade_id[partition.get(v, "Outros")] for v in G_filtrado.nodes()]

    # Arestas (mais transparentes para limpar o visual)
    nx.draw_networkx_edges(
        G_filtrado,
        pos,
        alpha=0.16,
        width=0.7,
        edge_color="#555555",
    )

    # Nós
    nx.draw_networkx_nodes(
        G_filtrado,
        pos,
        node_size=tamanho_nos,
        node_color=cores,
        cmap=plt.cm.tab20,
        alpha=0.9,
    )

    # Legenda dos gêneros musicais
    cmap = plt.cm.tab20
    norm = plt.Normalize(vmin=0, vmax=max(1, len(generos_ordenados) - 1))

    legenda = [
        mpatches.Patch(
            color=cmap(norm(comunidade_id[genero])),
            label=genero,
        )
        for genero in generos_ordenados
    ]

    plt.legend(
        handles=legenda,
        title="Gêneros musicais",
        loc="upper left",
        bbox_to_anchor=(1.01, 1),
        fontsize=9,
        title_fontsize=11,
    )

    # Rótulos apenas dos hubs
    labels_hubs = {v: v for v, grau in graus.items() if grau >= grau_minimo_hub}
    nx.draw_networkx_labels(
        G_filtrado,
        pos,
        labels=labels_hubs,
        font_size=9,
        font_weight="bold",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.75, edgecolor="none"),
    )

    """
    plt.title(
        "Rede de Colaboração Consolidada - Agrupada por Gênero Musical",
        fontsize=16,
        pad=25,
    )
    """
    ax.set_aspect("equal")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def distribuicao(G, arquivo_txt="distribuicao_graus_pk.txt"):
    total_nos = G.number_of_nodes()
    graus = [grau for no, grau in G.degree()]
    contagem_graus = collections.Counter(graus)

    if total_nos > 0 and arquivo_txt:
        with open(arquivo_txt, "w", encoding="utf-8") as f:
            f.write("k\tP(k)\tcontagem\n")
            for grau, frequencia in sorted(contagem_graus.items()):
                pk = frequencia / total_nos
                f.write(f"{grau}\t{pk:.8f}\t{frequencia}\n")

    x, y = [], []
    for grau, frequencia in sorted(contagem_graus.items()):
        if grau > 0:
            x.append(grau)
            y.append(frequencia)

    plt.figure(figsize=(10, 6))
    plt.loglog(x, y, "o", markersize=6, alpha=0.7)
    plt.title("Distribuição de Grau da Rede (Escala Log-Log)")
    plt.xlabel("Grau (k)")
    plt.ylabel("Frequência")
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.show()


def analisar_comunidades(G, partition):
    comunidades = collections.defaultdict(list)
    for artista, comunidade in partition.items():
        comunidades[comunidade].append(artista)

    comunidades_ordenadas = sorted(
        comunidades.items(),
        key=lambda x: len(x[1]),
        reverse=True,
    )

    print("\n==============================")
    print("COMUNIDADES POR GÊNERO MUSICAL")
    print("==============================")

    for i, (genero, artistas) in enumerate(comunidades_ordenadas, start=1):
        print(f"\nGênero / Comunidade: {genero}")
        print(f"Número de artistas: {len(artistas)}")
        print("Artistas:")
        for artista in sorted(artistas)[:20]:
            print(f"  - {artista}")
        if len(artistas) > 20:
            print(f"  ... e mais {len(artistas) - 20} artistas")

    print("\n==============================")


def distribuicao_generos(G, partition):
    # Agrupa os nós de G por gênero
    generos_dict = collections.defaultdict(list)
    for node in G.nodes():
        gen = partition.get(node, "Outros")
        generos_dict[gen].append(node)

    # Ordenação decrescente por quantidade de artistas
    generos_ordenados = sorted(
        generos_dict.keys(),
        key=lambda g: len(generos_dict[g]),
        reverse=True,
    )
    quantidades = [len(generos_dict[g]) for g in generos_ordenados]

    # Mapeamento de índice e colormap
    n_generos = len(generos_ordenados)
    comunidade_id = {g: i for i, g in enumerate(generos_ordenados)}
    cmap = plt.cm.gist_ncar if n_generos > 20 else plt.cm.tab20
    norm = plt.Normalize(vmin=0, vmax=max(1, n_generos - 1))
    cores = [cmap(norm(comunidade_id[g])) for g in generos_ordenados]

    plt.figure(figsize=(12, 6))
    plt.bar(generos_ordenados, quantidades, color=cores, alpha=0.85)

    plt.xlabel("Gênero musical", fontsize=12)
    plt.ylabel("Número de artistas", fontsize=12)
    #plt.title("Distribuição de artistas por gênero musical no ano de 2026", fontsize=14)
    plt.xticks(rotation=45, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.show()


# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

# 1. Carregar o mapeamento de gêneros (mestre ou semanais)
"""
# Se preferir carregar o mestre consolidado (`genero.csv`):
df_genero = pd.read_csv("genero.csv")
artista_para_genero = dict(
    zip(df_genero["artista"], df_genero["estilo_musical"])
)
"""
artista_para_genero = {}
for arquivo in arquivos:
    data_str = arquivo.replace("regional-br-weekly-", "").replace(".csv", "")
    arquivo_genero = f"genero-{data_str}.csv"
    try:
        df_g_week = pd.read_csv(arquivo_genero)
        for _, row in df_g_week.iterrows():
            artista_para_genero[row["artista"]] = row["estilo_musical"]
    except FileNotFoundError:
        pass  # Caso algum arquivo de gênero semanal específico não esteja na pasta

# 2. Construção do grafo consolidado
G = nx.Graph()

for arquivo in arquivos:
    try:
        df = pd.read_csv(arquivo)
        for nomes in df["artist_names"].dropna():
            artistas = [artista.strip() for artista in nomes.split(",")]
            G.add_nodes_from(artistas)
            for artista1, artista2 in combinations(artistas, 2):
                G.add_edge(artista1, artista2)
    except FileNotFoundError:
        print(f"Aviso: Arquivo {arquivo} não encontrado na pasta.")

print("Número total de vértices:", G.number_of_nodes())
print("Número total de arestas:", G.number_of_edges())

# 3. Atribuição de partição baseada estritamente no gênero
partition = {}
for node in G.nodes():
    partition[node] = artista_para_genero.get(node, "Outros")

num_comunidades = len(set(partition.values()))
print("Número de comunidades (gêneros):", num_comunidades)

# 4. Execuções de análise e plotagem
plot_grafo_geral(G)
distribuicao(G)
analisar_comunidades(G, partition)
plot_comunidades_por_genero(G, partition)
distribuicao_generos(G, partition)
df_clustering = analisar_agrupamento(G, considerar_pesos=False)

def validar_modelo_nulo(G, n_simulacoes=100):
    def calcular_metricas(grafo):
        c_medio = nx.average_clustering(grafo)
        transitividade = nx.transitivity(grafo)

        maior_comp = max(nx.connected_components(grafo), key=len)
        subgrafo = grafo.subgraph(maior_comp)
        caminho_medio = nx.average_shortest_path_length(subgrafo)

        return c_medio, transitividade, caminho_medio

    c_real, t_real, l_real = calcular_metricas(G)
    N = G.number_of_nodes()
    M = G.number_of_edges()

    er_resultados = []
    cfg_resultados = []

    for seed in range(n_simulacoes):
        # Modelo Nulo 1: Erdős-Rényi G(N, M)
        G_er = nx.gnm_random_graph(N, M, seed=seed)
        er_resultados.append(calcular_metricas(G_er))

        # Modelo Nulo 2: Modelo de Configuração (preserva os graus)
        G_cfg = G.copy()
        nx.double_edge_swap(G_cfg, nswap=5 * M, max_tries=200 * M, seed=seed)
        cfg_resultados.append(calcular_metricas(G_cfg))

    er_resultados = np.array(er_resultados)
    cfg_resultados = np.array(cfg_resultados)

    def resumir(nome, real, sim_array):
        media = np.mean(sim_array)
        desvio = np.std(sim_array, ddof=1)
        z_score = (real - media) / desvio if desvio > 0 else np.nan
        ic_inf, ic_sup = np.percentile(sim_array, [2.5, 97.5])
        print(
            f"{nome}: Real = {real:.4f} | Nulo = {media:.4f} ± {desvio:.4f} | "
            f"IC 95% = [{ic_inf:.4f}, {ic_sup:.4f}] | Z = {z_score:.2f}"
        )

    print(f"\n=== VALIDAÇÃO COM MODELOS NULOS (N={N}, M={M}, {n_simulacoes} simulações) ===")
    print("--- Comparação com Erdős-Rényi G(N, M) ---")
    resumir("Agrupamento Médio", c_real, er_resultados[:, 0])
    resumir("Transitividade   ", t_real, er_resultados[:, 1])
    resumir("Caminho Médio    ", l_real, er_resultados[:, 2])

    print("\n--- Comparação com Modelo de Configuração (Graus Preservados) ---")
    resumir("Agrupamento Médio", c_real, cfg_resultados[:, 0])
    resumir("Transitividade   ", t_real, cfg_resultados[:, 1])
    resumir("Caminho Médio    ", l_real, cfg_resultados[:, 2])


# Chamada da validação
validar_modelo_nulo(G, n_simulacoes=100)