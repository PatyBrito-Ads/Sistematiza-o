import streamlit as st
import pandas as pd
import minhastats as ms   # importa suas funções

st.title("Laboratório Estatístico Interativo")

# Upload do arquivo
arquivo = st.file_uploader("Envie um arquivo CSV", type="csv")

if arquivo:

    # Ler o CSV do ProUni
    df = pd.read_csv(
        arquivo,
        sep=";",
        encoding="utf-8-sigminhastt",
        on_bad_lines="skip"
        )

    # Remover linhas totalmente vazias
    df = df.dropna(how="all")

    #Criar coluna IDADE
    df["DATA_NASCIMENTO"] = pd.to_datetime(
      df["DATA_NASCIMENTO"],
      format="%d/%m/%Y",
      errors="coerce" 
    )

    hoje = pd.Timestamp.today()

    df["IDADE"] = (
        (hoje - df["DATA_NASCIMENTO"]).dt.days // 365
    )

    # Ano de nascimento
    df["ANO_NASCIMENTO"] = df["DATA_NASCIMENTO"].dt.year

    # Mês de nascimento
    df["MES_NASCIMENTO"] = df["DATA_NASCIMENTO"].dt.month

    # Percentual da bolsa
    df["BOLSA_PCT"] = df["TIPO_BOLSA"].map({
        "BOLSA INTEGRAL": 100,
        "BOLSA PARCIAL 50%": 50
    })

    # Deficiente físico
    df["DEFICIENTE"] = df["BENEFICIARIO_DEFICIENTE_FISICO"].map({
        "S": 1,
        "N": 0
    })

    st.write("Dados carregados:")
    st.dataframe(df)

    # Selecionar apenas colunas numéricas
    colunas_numericas = df.select_dtypes(include="number").columns

    coluna = st.selectbox(
       "Escolha uma coluna numérica:",
       colunas_numericas
    )

    # Converter para lista
    dados = df[coluna].dropna().tolist()

    st.subheader("Resultados Estatísticos")

    st.write("Média:", ms.media(dados))
    st.write("Mediana:", ms.mediana(dados))
    st.write("Amplitude:", ms.amplitude(dados))
