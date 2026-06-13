import seaborn as sns
import seaborn.objects as so
import matplotlib.pyplot as plt

# Cargar el dataset de ejemplo desde la librería
healthexp = sns.load_dataset("healthexp")

# Graficamos los datos del DataSet
(
    so.Plot(healthexp,"Year","Spending_USD",color="Country")
    .add(so.Area(alpha=.7),so.Stack())
    .show()
)