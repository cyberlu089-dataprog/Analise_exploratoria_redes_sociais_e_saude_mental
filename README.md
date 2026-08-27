# 📊 Analytics de Tempo de Tela & Saúde Mental em 2026

[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

> **Solução de Business Intelligence e Análise Exploratória de Dados (EDA) para cruzar o tempo de tela e hábitos nas redes sociais com a saúde física e mental.**

---

## 📌 Visão Geral do Projeto

Este repositório contém um projeto analítico completo de BI focado em investigar as correlações entre o **tempo de tela em redes sociais** e indicadores psicológicos e comportamentais (níveis de ansiedade, horas de sono, autoestima, comparação social, solidão e FOMO).

A solução engloba a extração automatizada via **Python (Kaggle API)**, higienização e tradução completa (EN → PT-BR) via **Power Query (ETL)**, modelagem analítica com **fórmulas DAX** e um **Dashboard executivo no Power BI**.

---

## ⚠️ Nota sobre a Origem dos Dados (Disclaimer)

> [!IMPORTANT]
> **DADOS SINTÉTICOS PARA PRÁTICA DE EDA**: O conjunto de dados utilizado (`uditjain13/social-media-screen-time-and-mental-health-2026`) é **totalmente sintético (simulado)**, gerado programaticamente para refletir relações estatísticas plausíveis entre o uso de tecnologia e o bem-estar. O propósito deste repositório é demonstrar arquitetura de dados, pipeline de ETL, engenharia de atributos, modelagem em DAX e design de dashboards interativos no Power BI.

---

## 🏛️ Arquitetura da Solução & Pipeline de Dados

A solução foi desenvolvida adotando os princípios de **Engenharia de Software** e **Separação de Responsabilidades (SoC)**:

```mermaid
flowchart TD
    A[Dataset Kaggle: uditjain13/social-media-screen-time-and-mental-health-2026] -->|Kaggle API / Python| B[Script de Ingestão: extracao_dados_kaggle.py]
    B -->|Pandas / Exportação Excel| C[Staging File: dados_tempo_tela_saude_mental.xlsx]
    C -->|Engine M / Power Query| D[ETL: Limpeza, Tipagem e Tradução EN -> PT-BR]
    D -->|Modelo Tabular| E[Power BI Desktop & Medidas DAX]
    E -->|Relatório Interativo| F[Dashboard Final: Páginas 1 e 2]

