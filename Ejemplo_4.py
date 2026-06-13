import seaborn as sns
import seaborn.objects as so
import matplotlib.pyplot as plt

# Cargar el dataset de ejemplo desde la librería
healthexp = sns.load_dataset("healthexp")

# Graficamos los datos del DataSet
p = so.Plot(healthexp,"Year","Spending_USD").facet("Country",wrap=3)
p = p.add(so.Area(), x="Spending_USD", y="Year", orient="y")
p.show()