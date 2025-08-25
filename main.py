
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def resumo(df: pd.DataFrame) -> str:
    linhas = [
        f"Linhas: {len(df)}",
        f"Colunas: {len(df.columns)}",
        "Tipos:",
        str(df.dtypes),
        "\nEstatísticas (numéricas):",
        str(df.describe(include='number').T)
    ]
    return "\n".join(linhas)

def salvar_graficos_basicos(df: pd.DataFrame, outdir: Path, max_cols=5):
    outdir.mkdir(parents=True, exist_ok=True)
    num_cols = df.select_dtypes(include='number').columns[:max_cols]
    for col in num_cols:
        plt.figure()
        df[col].dropna().hist(bins=20)
        plt.title(f"Histograma - {col}")
        plt.savefig(outdir / f"hist_{col}.png", bbox_inches="tight")
        plt.close()

def gerar_relatorio_html(df: pd.DataFrame, path: Path):
    conteudo = f"""
    <html><head><meta charset="utf-8"><title>Relatório</title></head>
    <body>
    <h1>Relatório de Análise</h1>
    <pre>{resumo(df)}</pre>
    <h2>Colunas Categóricas (value_counts)</h2>
    """
    cat_cols = df.select_dtypes(exclude='number').columns[:5]
    for col in cat_cols:
        conteudo += f"<h3>{col}</h3><pre>{df[col].value_counts().head(20)}</pre>"
    conteudo += "</body></html>"
    path.write_text(conteudo, encoding="utf-8")
    print(f"✅ Relatório HTML salvo em {path}")

def main():
    if len(sys.argv) < 2:
        print("Uso: python analisador_csv.py caminho/arquivo.csv")
        sys.exit(1)
    csv_path = Path(sys.argv[1])
    if not csv_path.exists():
        print("Arquivo não encontrado:", csv_path)
        sys.exit(1)
    df = pd.read_csv(csv_path)
    print(resumo(df))
    outdir = csv_path.parent / "relatorio_figs"
    salvar_graficos_basicos(df, outdir)
    gerar_relatorio_html(df, csv_path.parent / "relatorio.html")

if __name__ == "__main__":
    main()
