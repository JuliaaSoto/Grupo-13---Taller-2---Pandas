import pandas as pd

tabla = pd.read_csv("input/peliculas.csv")

def apreciacion (calificacion):

    if calificacion >= 8.5:

        return "Excelente"
    
    elif calificacion < 8.5 and calificacion >= 7.0:

        return "Buena"

    elif calificacion < 7.0 and calificacion >= 5.0:

        return "Regular"
    
    elif calificacion < 5.0 and calificacion >= 3.0:

        return "Mala"
    
    elif calificacion < 3.0 and calificacion >= 0.0:

        return "Pesima"


tabla["clasica"] = (tabla["anio"] < 1995).map({True: 'Sí', False: 'No'})
tabla["apreciacion"] = tabla["calificacion"].apply(apreciacion)

nuevo = tabla[["titulo", "genero", "calificacion", "clasica", "apreciacion"]]

nuevo.to_csv("output/Analisis.csv", index=False)

promedio_genero = nuevo.groupby("genero")["calificacion"].mean()
conteo_genero = nuevo.groupby("genero")["titulo"].count()

resultado = pd.DataFrame({
    "Promedio": promedio_genero,
    "Cantidad": conteo_genero
})

resultado.to_excel("output/Analisis.xlsx")