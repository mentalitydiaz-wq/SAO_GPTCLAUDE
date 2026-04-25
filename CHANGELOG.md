# CHANGELOG

## [2026-04-25]
- Criada estrutura base do projeto: `main.py`, `generator.py`, `config.py`
- Criada pasta `data/` com CSV de exemplo (`leads.csv`) e pasta `output/`
- Sistema lê CSV, valida colunas obrigatórias, filtra leads com score >= 80
- Gera `report_YYYY-MM-DD_free.txt` (top 5) e `report_YYYY-MM-DD_premium.txt` (top 20)
- Estado atual: sistema base funcional — lê CSV e gera dois relatórios .txt legíveis
