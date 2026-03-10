import pandas as pd
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet

# Leer Excel
df = pd.read_excel("ventas.xlsx")

# Grafica de ventas
plt.figure(figsize=(8, 4))
plt.plot(df["Mes"], df["Ventas"], marker="o", color="blue", label="Ventas")
plt.plot(df["Mes"], df["Gastos"], marker="o", color="red", label="Gastos")
plt.plot(df["Mes"], df["Ganancia"], marker="o", color="green", label="Ganancia")
plt.title("Reporte Anual de Ventas")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("grafica.png")
plt.close()
print("Grafica generada")

# Crear PDF
doc = SimpleDocTemplate("reporte_ventas.pdf", pagesize=letter)
styles = getSampleStyleSheet()
contenido = []

contenido.append(Paragraph("Reporte Anual de Ventas 2026", styles["Title"]))
contenido.append(Spacer(1, 20))
contenido.append(Paragraph("Resumen ejecutivo generado automaticamente.", styles["Normal"]))
contenido.append(Spacer(1, 20))
contenido.append(Image("grafica.png", width=450, height=250))
contenido.append(Spacer(1, 20))

# Tabla de datos
tabla_datos = [["Mes", "Ventas", "Gastos", "Ganancia"]]
for _, row in df.iterrows():
    tabla_datos.append([row["Mes"], f"${row['Ventas']:,}", f"${row['Gastos']:,}", f"${row['Ganancia']:,}"])

tabla = Table(tabla_datos)
tabla.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1A56A0")),
    ("TEXTCOLOR",  (0,0), (-1,0), colors.white),
    ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.whitesmoke, colors.lightgrey]),
    ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
    ("ALIGN", (0,0), (-1,-1), "CENTER"),
]))

contenido.append(tabla)
doc.build(contenido)
print("Reporte PDF generado: reporte_ventas.pdf")
