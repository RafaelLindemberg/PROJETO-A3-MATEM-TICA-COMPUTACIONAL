import time
import heapq
from collections import deque

# ============================================================
# Grafo de Feira de Santana - Distritos e Cidades Vizinhas
# Baseado no ANEXO I da Atividade A3
# Vértices: F=Feira de Santana, B=Bonfim de Feira, G=Gov. João Durval Carneiro,
#           H=Humildes, J=Jaguara, M=Maria Quitéria, T=Tiquaruçu, W=Jaíba,
#           A=Anguera, C=Conceição da Feira, S=Santanópolis, TQ=Tanquinho,
#           I=Ipecaetá, Sg=São Gonçalo dos Campos, Cj=Conceição do Jacuípe,
#           AM=Amélia Rodrigues, SA=Santo Amaro, SFe=São Francisco do Conde
# ============================================================

grafo = {
    'F':  [('H', 12), ('M', 15), ('T', 18), ('J', 22), ('B', 25), ('W', 20),
           ('G', 28), ('A', 31), ('C', 20), ('Cj', 28)],
    'H':  [('F', 12), ('A', 22), ('M', 10)],
    'M':  [('F', 15), ('H', 10), ('T', 9), ('W', 12), ('Sg', 20)],
    'T':  [('F', 18), ('M', 9), ('I', 26)],
    'J':  [('F', 22), ('S', 18), ('TQ', 16)],
    'B':  [('F', 25)],
    'W':  [('F', 20), ('M', 12), ('SFe', 22)],
    'G':  [('F', 28)],
    'A':  [('F', 31), ('H', 22)],
    'C':  [('F', 20)],
    'Cj': [('F', 28), ('AM', 24), ('SA', 32)],
    'S':  [('J', 18)],
    'TQ': [('J', 16)],
    'I':  [('T', 26)],
    'Sg': [('M', 20)],
    'AM': [('Cj', 24)],
    'SA': [('Cj', 32)],
    'SFe': [('W', 22)],
}

inicio = 'S'
destino = 'SA'

# ============================================================
# 1. BFS - Busca em Largura (menor número de arestas)
# ============================================================
def bfs(grafo, inicio, destino):
    t0 = time.perf_counter()
    
    visitados = set()
    fila = deque()
    fila.append((inicio, [inicio]))
    visitados.add(inicio)

    while fila:
        no_atual, caminho = fila.popleft()
        if no_atual == destino:
            tf = time.perf_counter()
            return caminho, tf - t0
        for vizinho, _ in grafo.get(no_atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append((vizinho, caminho + [vizinho]))

    tf = time.perf_counter()
    return None, tf - t0


# ============================================================
# 2. DFS - Busca em Profundidade (pode não ser caminho ótimo)
# ============================================================
def dfs(grafo, inicio, destino):
    t0 = time.perf_counter()

    visitados = set()
    pilha = [(inicio, [inicio])]

    while pilha:
        no_atual, caminho = pilha.pop()
        if no_atual == destino:
            tf = time.perf_counter()
            return caminho, tf - t0
        if no_atual not in visitados:
            visitados.add(no_atual)
            for vizinho, _ in reversed(grafo.get(no_atual, [])):
                if vizinho not in visitados:
                    pilha.append((vizinho, caminho + [vizinho]))

    tf = time.perf_counter()
    return None, tf - t0


# ============================================================
# 3. Dijkstra - Menor custo (caminho mais curto em distância)
# ============================================================
def dijkstra(grafo, inicio, destino):
    t0 = time.perf_counter()

    distancias = {no: float('inf') for no in grafo}
    distancias[inicio] = 0
    anteriores = {no: None for no in grafo}
    heap = [(0, inicio)]

    while heap:
        custo_atual, no_atual = heapq.heappop(heap)
        if no_atual == destino:
            break
        if custo_atual > distancias[no_atual]:
            continue
        for vizinho, peso in grafo.get(no_atual, []):
            novo_custo = custo_atual + peso
            if novo_custo < distancias[vizinho]:
                distancias[vizinho] = novo_custo
                anteriores[vizinho] = no_atual
                heapq.heappush(heap, (novo_custo, vizinho))

    # Reconstruir caminho
    caminho = []
    no = destino
    while no is not None:
        caminho.append(no)
        no = anteriores[no]
    caminho.reverse()

    tf = time.perf_counter()

    if caminho[0] == inicio:
        return caminho, distancias[destino], tf - t0
    return None, float('inf'), tf - t0


# ============================================================
# Execução: média de 100 execuções
# ============================================================
N = 100

# BFS
tempos_bfs = []
caminho_bfs = None
for _ in range(N):
    caminho_bfs, t = bfs(grafo, inicio, destino)
    tempos_bfs.append(t)
media_bfs = (sum(tempos_bfs) / N) * 1000  # em ms

# DFS
tempos_dfs = []
caminho_dfs = None
for _ in range(N):
    caminho_dfs, t = dfs(grafo, inicio, destino)
    tempos_dfs.append(t)
media_dfs = (sum(tempos_dfs) / N) * 1000  # em ms

# Dijkstra
tempos_dijk = []
caminho_dijk = None
dist_dijk = 0
for _ in range(N):
    caminho_dijk, dist_dijk, t = dijkstra(grafo, inicio, destino)
    tempos_dijk.append(t)
media_dijk = (sum(tempos_dijk) / N) * 1000  # em ms

# ============================================================
# Resultados
# ============================================================
print("=" * 60)
print("RESULTADOS - BUSCA DE CAMINHO: S (Santanópolis) -> SA (Santo Amaro)")
print("=" * 60)

print(f"\n[BFS] Caminho encontrado: {' -> '.join(caminho_bfs)}")
print(f"[BFS] Tempo médio (100 execuções): {media_bfs:.6f} ms")

print(f"\n[DFS] Caminho encontrado: {' -> '.join(caminho_dfs)}")
print(f"[DFS] Tempo médio (100 execuções): {media_dfs:.6f} ms")

print(f"\n[Dijkstra] Caminho encontrado: {' -> '.join(caminho_dijk)}")
print(f"[Dijkstra] Distância total: {dist_dijk} km")
print(f"[Dijkstra] Tempo médio (100 execuções): {media_dijk:.6f} ms")

print("\n" + "=" * 60)
print("TABELA RESUMO")
print("=" * 60)
print(f"{'Algoritmo':<12} {'Caminho':<35} {'Tempo Médio':>15}")
print("-" * 62)
print(f"{'BFS':<12} {' -> '.join(caminho_bfs):<35} {media_bfs:.6f} ms")
print(f"{'DFS':<12} {' -> '.join(caminho_dfs):<35} {media_dfs:.6f} ms")
print(f"{'Dijkstra':<12} {' -> '.join(caminho_dijk):<35} {media_dijk:.6f} ms")
print("=" * 60)
