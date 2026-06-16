"""
analise_pandas.py — Requisito Opcional RO1
ClearBank | Análise financeira com pandas

Versão alternativa do pipeline usando pd.read_csv() e groupby.
Os resultados devem ser idênticos aos da solução nativa em desafio-final.ipynb.

Uso:
    python analise_pandas.py
"""

import pandas as pd
import json
from datetime import datetime

ARQUIVO_CSV = "transacoes.csv"
LIMITE_SUSPEITO = 10000.00


def carregar_e_limpar(caminho: str) -> pd.DataFrame:
    """Lê o CSV com pandas e aplica as mesmas regras de validação da solução nativa."""
    try:
        df = pd.read_csv(caminho, dtype=str)
    except FileNotFoundError:
        print(f"[ERRO] Arquivo '{caminho}' não encontrado.")
        return pd.DataFrame()

    total_lidas = len(df)

    # id vazio ou não numérico
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    df = df.dropna(subset=["id"])

    # cliente_id vazio
    df["cliente_id"] = df["cliente_id"].str.strip()
    df = df[df["cliente_id"].notna() & (df["cliente_id"] != "")]

    # data em formato inválido
    df["data"] = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")
    df = df.dropna(subset=["data"])

    # tipo inválido
    df["tipo"] = df["tipo"].str.strip().str.lower()
    df = df[df["tipo"].isin(["credito", "debito"])]

    # valor não numérico ou <= 0
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df = df.dropna(subset=["valor"])
    df = df[df["valor"] > 0]

    invalidas = total_lidas - len(df)
    print(f"Total de linhas lidas : {total_lidas}")
    print(f"Linhas válidas        : {len(df)}")
    print(f"Linhas inválidas      : {invalidas}")

    df["mes"] = df["data"].dt.strftime("%Y-%m")
    return df


def calcular_metricas(df: pd.DataFrame) -> pd.DataFrame:
    """Agrupa por mês e calcula as métricas financeiras."""
    credito = df[df["tipo"] == "credito"].groupby("mes")["valor"].sum().rename("total_credito")
    debito  = df[df["tipo"] == "debito"].groupby("mes")["valor"].sum().rename("total_debito")
    qtd     = df.groupby("mes")["valor"].count().rename("quantidade")
    media   = df.groupby("mes")["valor"].mean().rename("media")
    maior   = df.groupby("mes")["valor"].max().rename("maior_valor")
    menor   = df.groupby("mes")["valor"].min().rename("menor_valor")

    resumo = pd.concat([qtd, credito, debito, media, maior, menor], axis=1).fillna(0)
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]
    return resumo.sort_index()


def exibir_relatorio_pandas(df: pd.DataFrame, resumo: pd.DataFrame) -> None:
    """Formata e exibe o relatório mensal no terminal."""
    def fmt(v: float) -> str:
        return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    data_min = df["data"].min().strftime("%Y-%m-%d")
    data_max = df["data"].max().strftime("%Y-%m-%d")
    dias = (df["data"].max() - df["data"].min()).days

    print("\n" + "=" * 52)
    print("    RELATÓRIO FINANCEIRO (PANDAS) — CLEARBANK")
    print("=" * 52)
    print(f"Período analisado : {data_min} → {data_max}")
    print(f"Dias no período   : {dias}")
    print("=" * 52)
    print("\n=== RELATÓRIO MENSAL ===")

    for mes, row in resumo.iterrows():
        print(f"\nMês: {mes}")
        print(f"  Transações   : {int(row['quantidade'])}")
        print(f"  Total crédito: {fmt(row['total_credito'])}")
        print(f"  Total débito : {fmt(row['total_debito'])}")
        print(f"  Saldo        : {fmt(row['saldo'])}")
        print(f"  Média        : {fmt(row['media'])}")
        print(f"  Maior valor  : {fmt(row['maior_valor'])}")
        print(f"  Menor valor  : {fmt(row['menor_valor'])}")

    suspeitas = df[df["valor"] > LIMITE_SUSPEITO]
    print("\n" + "=" * 52)
    print("===== TRANSAÇÕES SUSPEITAS =====")
    if len(suspeitas) > 0:
        for _, s in suspeitas.iterrows():
            print(f"  ID: {int(s['id'])} | Cliente: {s['cliente_id']} "
                  f"| Data: {s['data'].strftime('%Y-%m-%d')} | Valor: {fmt(s['valor'])}")
    else:
        print("  Nenhuma transação suspeita encontrada.")
    print("=" * 52)


def comparar_com_nativo(resumo_pd: pd.DataFrame, caminho_json: str = "relatorio.json") -> None:
    """Compara os resultados pandas com os da solução nativa (relatorio.json)."""
    try:
        with open(caminho_json, encoding="utf-8") as f:
            nativo = json.load(f)
    except FileNotFoundError:
        print("[AVISO] relatorio.json não encontrado; execute o notebook primeiro.")
        return

    resumo_nativo = nativo["resumo_mensal"]
    divergencia = False

    for mes in sorted(resumo_nativo.keys()):
        if mes not in resumo_pd.index:
            print(f"[AVISO] Mês {mes} não encontrado no resultado pandas.")
            divergencia = True
            continue
        for campo in ("total_credito", "total_debito", "saldo"):
            v_nativo = resumo_nativo[mes][campo]
            v_pandas = resumo_pd.loc[mes, campo]
            if abs(v_pandas - v_nativo) > 0.01:
                print(f"[DIVERGÊNCIA] {mes} / {campo}: nativo={v_nativo}, pandas={v_pandas}")
                divergencia = True

    if not divergencia:
        print("\n✔ Resultados idênticos à solução nativa!")
    else:
        print("\n⚠ Divergências encontradas — revise os critérios de validação.")


# ──────────────────────────────────────────────
# Execução
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 52)
    print("         ANÁLISE COM PANDAS — CLEARBANK")
    print("=" * 52 + "\n")

    df = carregar_e_limpar(ARQUIVO_CSV)
    if df.empty:
        raise SystemExit(1)

    resumo = calcular_metricas(df)
    exibir_relatorio_pandas(df, resumo)
    comparar_com_nativo(resumo)
