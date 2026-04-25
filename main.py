import sys
import pandas as pd
from config import REQUIRED_COLUMNS
from generator import generate_reports


def main():
    csv_path = "data/leads.csv"

    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        sys.exit(f"Erro: ficheiro não encontrado — {csv_path}")

    if df.empty:
        sys.exit("Erro: o CSV está vazio.")

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        sys.exit(f"Erro: colunas em falta no CSV — {', '.join(missing)}")

    generate_reports(df)


if __name__ == "__main__":
    main()
