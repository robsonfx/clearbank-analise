# Desafio Final — Análise Financeira com Python

Esse projeto é o desafio final do módulo de Python para análise de dados. A ideia é simular uma situação real: a fintech ClearBank exporta mensalmente o histórico de transações dos clientes em CSV, mas o arquivo chega cheio de problemas — campos vazios, valores inválidos, datas mal formatadas. O trabalho é limpar isso tudo e gerar um relatório útil.

## O que o projeto faz

O notebook lê o arquivo `transacoes.csv`, valida cada linha, descarta as inválidas sem travar o programa e processa os dados limpos para gerar:

- Métricas mensais: total de crédito, débito, saldo, média, maior e menor valor
- Identificação de transações suspeitas (acima de R$ 10.000)
- Relatório formatado no terminal
- Exportação do resultado em `relatorio.json`
- Gráfico de barras salvo como `grafico.png`

## Arquivos

| Arquivo | Descrição |
|---|---|
| `desafio-final.ipynb` | Notebook principal com todo o código e saídas salvas |
| `transacoes.csv` | Arquivo de entrada com dados válidos e inválidos para teste |
| `relatorio.json` | Relatório gerado automaticamente ao rodar o notebook |
| `grafico.png` | Gráfico de crédito, débito e saldo por mês |
| `analise_pandas.py` | Versão alternativa usando pandas (requisito opcional) |

## Como executar

**No Google Colab:**
1. Faça upload do `desafio-final.ipynb` e do `transacoes.csv` para o mesmo diretório
2. Abra o notebook e vá em **Runtime → Run all**
3. Os arquivos `relatorio.json` e `grafico.png` serão gerados na mesma pasta

**Localmente (Jupyter):**
```bash
pip install pandas matplotlib
jupyter notebook desafio-final.ipynb
```

Rode todas as células em ordem. O `transacoes.csv` precisa estar na mesma pasta que o notebook.

## Saídas geradas

Ao rodar o notebook, você verá no terminal o relatório com os dados de cada mês e as transações suspeitas sinalizadas. Dois arquivos são criados automaticamente: o `relatorio.json` com as métricas estruturadas e o `grafico.png` com a visualização.

## Observações

- O código usa apenas o módulo `csv` nativo para leitura (sem pandas na solução principal)
- Linhas inválidas são descartadas silenciosamente — o programa não quebra por causa de um dado ruim
- O arquivo `analise_pandas.py` é a versão opcional com pandas e compara os resultados com o `relatorio.json` para confirmar que estão idênticos
