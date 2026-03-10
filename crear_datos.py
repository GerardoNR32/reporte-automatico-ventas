import openpyxl
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Ventas"

# Encabezados
ws.append(["Mes", "Ventas", "Gastos", "Ganancia"])

# Datos de ejemplo
datos = [
    ["Enero",    45000, 30000, 15000],
    ["Febrero",  52000, 33000, 19000],
    ["Marzo",    48000, 31000, 17000],
    ["Abril",    61000, 35000, 26000],
    ["Mayo",     57000, 34000, 23000],
    ["Junio",    70000, 38000, 32000],
    ["Julio",    65000, 36000, 29000],
    ["Agosto",   72000, 39000, 33000],
    ["Septiembre",68000, 37000, 31000],
    ["Octubre",  75000, 40000, 35000],
    ["Noviembre",80000, 42000, 38000],
    ["Diciembre",95000, 45000, 50000],
]

for fila in datos:
    ws.append(fila)

wb.save("ventas.xlsx")
print("Archivo ventas.xlsx")