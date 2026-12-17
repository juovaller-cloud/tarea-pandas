import pandas as pd 
import numpy as np  #Para manejar datos que mejor que numpy?
import matplotlib.pyplot as plt 

documento = pd.read_csv("peliculas.csv")

peliculas = documento[["titulo", "genero", "calificacion"]].copy()
peliculas["clasica"] = documento["anio"] < 1995
nota = documento["calificacion"]

condiciones = [     #para relacionar rapidamente la condicion de calificacion nos sirve numpy
    nota > 8.5, #0 con 0
    (nota >= 7.0) & (nota <= 8.5),# 1 con 1 etc
    (nota >= 5.0) & (nota < 7.0),
    (nota >= 3.0) & (nota < 5.0),
    (nota >= 0.0) & (nota < 3.0)
]

categorias = [
    "Excelente", #este cero con el cero de arriba etc
    "Buena",
    "Regular",
    "Mala",
    "Pésima"
]
#justo aqui np.select verifica el argumento condiciones y si cumple lo relaciona con su respectiva posicion en categorias
peliculas["Apreciacion"] = np.select(
    condiciones,
    categorias,
    default=""
)   


peliculas.to_csv(
    "salida.csv",
    index=False,
)


promedios = documento.groupby("genero")["calificacion"].mean()

promedios.plot(kind="bar")
plt.title("Promedio de calificacion por genero")
plt.xlabel("Genero")
plt.ylabel("Calificacion promedio")
plt.tight_layout()
plt.savefig("calificacionxgenero.png")
plt.close()


cantidades = documento["genero"].value_counts()

cantidades.plot(kind="bar")
plt.title("Numero de peliculas por genero")
plt.xlabel("Genero")
plt.ylabel("Cantidad de peliculas")
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()
