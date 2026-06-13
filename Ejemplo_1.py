import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="ticks",palette="pastel")

# Load the example tips dataset
tips = sns.load_dataset("tips")

# Draw a nested boxplot to show bills by day and time
sns.boxplot(x="day",y="total_bill",
            hue="smoker",palette=["m","g"],
            data=tips)
sns.despine(offset=10,trim=True)
plt.show()

print('''
Es súper importante revisar la Documentación y ante cualquier duda que tengamos de cómo personalizar ó 
errores ó integraciones y demás, vallamos siempre a las fuentes y en este caso la fuente es la 
documentación de la librería o biblioteca que usamos en Python.
''')