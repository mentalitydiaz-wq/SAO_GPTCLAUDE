import pandas as pd
from datetime import date
from pathlib import Path
from config import MIN_SCORE, FREE_LIMIT, PREMIUM_LIMIT


def format_lead(row):
    return (
        f"{row['nome']} — {row['cidade']} — Score {int(row['opportunity_score'])}\n"
        f"Problema: {row['score_explicacao']}\n"
        f"Oportunidade: alta probabilidade de conversão com ads"
    )


def generate_reports(df):
    qualified = df[df["opportunity_score"] >= MIN_SCORE].sort_values(
        "opportunity_score", ascending=False
    )

    today = date.today().isoformat()
    output_dir = Path("output")

    _write_report(qualified.head(FREE_LIMIT), output_dir / f"report_{today}_free.txt", "RELATÓRIO GRATUITO — TOP 5 OPORTUNIDADES")
    _write_report(qualified.head(PREMIUM_LIMIT), output_dir / f"report_{today}_premium.txt", "RELATÓRIO PREMIUM — TOP 20 OPORTUNIDADES")


def _write_report(df, filepath, title):
    lines = [title, "=" * len(title), ""]

    for _, row in df.iterrows():
        lines.append(format_lead(row))
        lines.append("")

    filepath.write_text("\n".join(lines), encoding="utf-8")
    print(f"Gerado: {filepath} ({len(df)} leads)")
