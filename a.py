import pandas as pd
import matplotlib.pyplot as plt

#Grafico de setores
df = pd.read_csv("detailed_ev_charging_stations.csv")
df2 = pd.read_csv("pbev_2025_veiculos_eletricos.csv")
coluna = "Cost (USD/kWh)"
df = df.dropna(subset=[coluna])
df["Faixa"] = pd.cut(df[coluna], bins=5)
contagem = df["Faixa"].value_counts().sort_index()

plt.figure(figsize=(7,7))
plt.pie(contagem, labels=contagem.index.astype(str), autopct="%1.1f%%", startangle=90)
plt.axis("equal")
plt.title("Preço das recargas elétrica em USD/kwh")
plt.show()

#Grafico de barras
coluna = "Charger Type"
contagem = df[coluna].value_counts().sort_index()

plt.figure(figsize=(8,5))
plt.bar(contagem.index.astype(str), contagem.values)
plt.title("Tipo de carregador presente em posto de recarga elétrica")
plt.ylim(1500, 1800)
plt.xlabel("Tipo de carregador")
plt.ylabel("Quantidade")
plt.xticks(rotation=15)
plt.show()

#Histrograma
coluna = "Installation Year"

plt.figure(figsize=(8,5))
plt.hist(df[coluna], bins=14, edgecolor ="black")
plt.ylim(bottom=300)
plt.xticks([2010, 2023])
plt.xlabel("Ano de instalação")
plt.ylabel("Postos instalados")
plt.title("Ano de instação de pontos de recarga elétrica")
plt.show()

#Boxplot
coluna = "Reviews (Rating)"

plt.figure(figsize=(8,5))
plt.boxplot(df[coluna])
plt.title("Avaliação dos usuários em relação aos pontos de recarga elétrica")
plt.ylabel("Notas")
plt.grid(axis="y")              
plt.show()

#Estatistica descritiva
colunas = ["Autonomia_km", "Consumo_MJ_km"]

nomes = {
    "Autonomia_km": "Autonomia de carros elétricos em KM",
    "Consumo_MJ_km": "Consumo de Megajoule por KM"
}

for coluna in colunas:

    print(f"\n===== {coluna} =====")

    dados = pd.to_numeric(df2[coluna], errors="coerce").dropna()

    media = dados.mean()
    mediana = dados.median()
    moda = dados.mode()[0]

    print(f"Media: {media:.2f}")
    print(f"Mediana: {mediana:.2f}")
    print(f"Moda: {moda:.2f}")

    amplitude = dados.max() - dados.min()
    variancia = dados.var()
    desvio_padrao = dados.std()

    print(f"Amplitude: {amplitude:.2f}")
    print(f"Variancia: {variancia:.2f}")
    print(f"Desvio padrao: {desvio_padrao:.2f}")

    q1 = dados.quantile(0.25)
    q2 = dados.quantile(0.50)
    q3 = dados.quantile(0.75)

    print(f"Q1: {q1:.2f}")
    print(f"Q2: {q2:.2f}")
    print(f"Q3: {q3:.2f}")