# Arquivo de funções estatísticas

import math

# Média
def media(dados):
    return sum(dados) / len(dados)

# Mediana
def mediana(dados):
    dados = sorted(dados)
    n = len(dados)
    if n % 2 == 0:
        return (dados[n//2 - 1] + dados[n//2]) / 2
    else:
        return dados[n//2]

# Moda
def moda(dados):
    frequencias = {}
    for valor in dados:
        frequencias[valor] = frequencias.get(valor, 0) + 1
    maior_freq = max(frequencias.values())
    modas = []

    for valor, freq in frequencias.items():
        if freq == maior_freq:
            modas.append(valor)
    return modas

# Amplitude
def amplitude(dados):
    return max(dados) - min(dados)

# Variância Populacional
def variancia_populacional(dados):
    m = media(dados)
    soma = 0
    for x in dados:
        soma += (x - m) ** 2
    return soma / len(dados)

# Variância Amostral
def variancia_amostral(dados):
    m = media(dados)
    soma = 0
    for x in dados:
        soma += (x - m) ** 2
    return soma / (len(dados) - 1)

# Desvio Padrão Populacional
def desvio_padrao_populacional(dados):
    return math.sqrt(variancia_populacional(dados))

# Desvio Padrão Amostral
def desvio_padrao_amostral(dados):
    return math.sqrt(variancia_amostral(dados))

# Percentil
def percentil(dados, p):
    dados = sorted(dados)
    k = (len(dados) - 1) * (p / 100)
    inferior = int(k)
    superior = min(inferior + 1, len(dados) - 1)
    peso = k - inferior
    return (
        dados[inferior] * (1 - peso)
        + dados[superior] * peso
    )

# Quartil
def quartil(dados, q):
    percentis = {
        1: 25,
        2: 50,
        3: 75
    }
    return percentil(dados, percentis[q])

# Coeficiente Variação
def coeficiente_variacao(dados):
    return (
        desvio_padrao_amostral(dados)
        / media(dados)
    ) * 100

# Covariância
def covariancia(x, y):
    mx = media(x)
    my = media(y)
    soma = 0
    for xi, yi in zip(x, y):
        soma += (xi - mx) * (yi - my)
    return soma / (len(x) - 1)

# Correlação
def correlacao_pearson(x, y):
    cov = covariancia(x, y)

    dp_x = desvio_padrao_amostral(x)
    dp_y = desvio_padrao_amostral(y)

    return cov / (dp_x * dp_y)