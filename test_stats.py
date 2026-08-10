import numpy as np
import minhastats as ms

dados = [10, 20, 30, 40, 50]

TOL = 1e-6

assert abs(ms.media(dados) - np.mean(dados)) < TOL

assert abs(
    ms.variancia_populacional(dados)
    - np.var(dados)
) < TOL

assert abs(
    ms.variancia_amostral(dados)
    - np.var(dados, ddof=1)
) < TOL

assert abs(
    ms.desvio_padrao_populacional(dados)
    - np.std(dados)
) < TOL

assert abs(
    ms.desvio_padrao_amostral(dados)
    - np.std(dados, ddof=1)
) < TOL

print("Todos os testes passaram!")
