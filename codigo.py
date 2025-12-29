from fpdf import FPDF
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# ================= DADOS =================
arquivo = r"C:\Users\jully\OneDrive\Área de Trabalho\python\projetos\PROSPECCAO_interna\vendas_clientes\vendas_clientes.xlsx"
anos = [2022, 2023, 2024, 2025]

df = []
for ano in anos:
    temp = pd.read_excel(arquivo, sheet_name=str(ano))
    temp["Ano"] = ano
    df.append(temp)

dados = pd.concat(df)
dados.columns = dados.columns.str.lower()

# ================= MÉTRICAS =================
vendas_ano = dados.groupby("ano")["valor_venda"].sum()
top_clientes = (
    dados.groupby("cliente")["valor_venda"]
    .sum()
    .sort_values(ascending=False)
)

total = vendas_ano.sum()
crescimento = vendas_ano.pct_change().mean() * 100

# ================= PREVISÃO =================
X = np.array(vendas_ano.index).reshape(-1, 1)
y = vendas_ano.values

modelo = LinearRegression()
modelo.fit(X, y)

anos_futuros = np.array([2026, 2027, 2028]).reshape(-1, 1)
previsao = modelo.predict(anos_futuros)

# ================= GRÁFICO =================
plt.figure()
plt.plot(vendas_ano.index, vendas_ano.values, marker="o", label="Histórico")
plt.plot(anos_futuros.flatten(), previsao, linestyle="--", label="Projeção")
plt.title("Evolução e Projeção de Vendas")
plt.xlabel("Ano")
plt.ylabel("Valor de Vendas")
plt.legend()
plt.tight_layout()
plt.savefig("evolucao_vendas.png")
plt.close()

# ================= PDF =================
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Relatorio Executivo de Vendas", ln=True)

pdf.set_font("Arial", "", 12)
pdf.cell(0, 8, "Periodo analisado: 2022 a 2025", ln=True)
pdf.cell(0, 8, "Responsavel: Jully Shannaya", ln=True)

pdf.ln(10)
pdf.set_font("Arial", "B", 13)
pdf.cell(0, 10, "Visao Geral do Negocio", ln=True)

pdf.set_font("Arial", "", 11)
pdf.multi_cell(
    0,
    8,
    f"- Faturamento total no periodo: R$ {total:,.0f}\n"
    f"- Crescimento medio anual: {crescimento:.1f}%\n"
    f"- Tendencia identificada: crescimento consistente das vendas"
)

pdf.ln(5)
pdf.image("evolucao_vendas.png", w=170)

cliente_foco = top_clientes.idxmax()

pdf.ln(8)
pdf.set_font("Arial", "B", 13)
pdf.cell(0, 10, "Conclusao Executiva", ln=True)

pdf.set_font("Arial", "", 11)
pdf.multi_cell(
    0,
    8,
    f"- O negocio apresenta crescimento sustentavel com base na carteira atual.\n"
    f"- {cliente_foco} se destaca como o cliente mais estrategico em faturamento.\n"
    f"- Recomenda-se foco em retencao, relacionamento e aumento de ticket medio.\n"
    f"- Paralelamente, e indicado investir em prospeccao para reduzir dependencia futura."
)

pdf.output("Relatorio_Executivo_Vendas.pdf")
