# ==============================================================================
# Control de gastos
# Script de consola para registrar, mostrar, filtrar y totalizar gastos
# diarios guardados en un archivo CSV.
# ==============================================================================

import csv
from datetime import date
from pathlib import Path

# Aquí es la ruta donde se genera el archivo CSV.
# La carpeta "datos" se ubica junto a este script (gracias a __file__),
# para que funcione incluso si ejecutas el programa desde otro directorio.
RUTA_DATOS = Path(__file__).resolve().parent / "datos"
ARCHIVO = RUTA_DATOS / "gastos.csv"

# Columnas fijas del CSV: la fecha permite filtrar por día o mes, y
# concepto/monto describen cada gasto. Se usa al leer y al escribir el archivo.
CAMPOS = ["fecha", "concepto", "monto"]


# Lee el CSV y devuelve los gastos como una lista de diccionarios.
# Si el archivo no existe o está vacío, devuelve una lista vacía.
# Sirve además para aceptar CSV antiguos sin columna "fecha" (rellena "").
def cargar_gastos():
    if not ARCHIVO.exists():
        return []
    with ARCHIVO.open("r", newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        if not lector.fieldnames:
            return []
        return [
            {
                "fecha": (fila.get("fecha") or "").strip(),
                "concepto": (fila.get("concepto") or "").strip(),
                "monto": (fila.get("monto") or "").strip(),
            }
            for fila in lector
        ]


# Guarda la lista completa de gastos en el CSV de la ruta indicada arriba.
# Crea la carpeta "datos" si todavía no existe, para que guardar nunca falle.
# Se reescribe el archivo entero para mantener siempre las 3 columnas.
def guardar_gastos(gastos):
    RUTA_DATOS.mkdir(parents=True, exist_ok=True)
    with ARCHIVO.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(gastos)


# Convierte el texto del monto a número decimal positivo; si no es válido
# devuelve 0. Sirve para sumar totales sin que un dato corrupto detenga el script.
def monto_a_float(texto):
    try:
        valor = float(str(texto).replace(",", "."))
        return valor if valor > 0 else 0.0
    except (TypeError, ValueError):
        return 0.0


# Suma los montos de la lista de gastos y devuelve el total acumulado.
# Se usa tanto para el total general como para el total de cada filtro.
def total_acumulado(gastos):
    return sum(monto_a_float(gasto["monto"]) for gasto in gastos)


# Pide un texto obligatorio (concepto o búsqueda) y repite hasta que no esté vacío.
# Evita guardar registros sin concepto o hacer búsquedas en blanco.
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El concepto no puede estar vacío.")


# Pide un monto y valida que sea un número mayor que 0.
# Acepta coma o punto decimal y lo devuelve formateado con 2 decimales.
def pedir_monto():
    while True:
        texto = input("Monto: ").strip().replace(",", ".")
        try:
            monto = float(texto)
        except ValueError:
            print("El monto debe ser un número.")
            continue
        if monto <= 0:
            print("El monto debe ser mayor que 0.")
            continue
        return f"{monto:.2f}"


# Pide la fecha del gasto en formato YYYY-MM-DD; si se pulsa Enter usa hoy.
# Valida que la fecha exista antes de aceptarla.
def pedir_fecha():
    hoy = date.today().isoformat()
    while True:
        texto = input(f"Fecha (YYYY-MM-DD) [Enter para {hoy}]: ").strip()
        if not texto:
            return hoy
        try:
            return date.fromisoformat(texto).isoformat()
        except ValueError:
            print("Fecha inválida. Usa el formato YYYY-MM-DD.")


# Filtra los gastos cuya fecha empieza por el valor buscado.
# Como usa "startswith", sirve tanto para un día (2026-12-24) como para un mes (2026-12).
def filtrar_por_fecha(gastos, fecha):
    return [gasto for gasto in gastos if gasto["fecha"].startswith(fecha)]


# Filtra los gastos cuyo concepto contiene el texto buscado, sin distinguir
# mayúsculas ni minúsculas (búsqueda parcial).
def filtrar_por_concepto(gastos, concepto):
    busqueda = concepto.casefold()
    return [gasto for gasto in gastos if busqueda in gasto["concepto"].casefold()]


# Pide un filtro de fecha y valida los formatos YYYY-MM-DD (día) o YYYY-MM (mes).
# Repite la pregunta hasta que el formato sea correcto.
def pedir_filtro_fecha():
    while True:
        texto = input("Fecha o mes (YYYY-MM-DD / YYYY-MM): ").strip()
        try:
            if len(texto) == 7:
                date.fromisoformat(texto + "-01")
            else:
                date.fromisoformat(texto)
            return texto
        except ValueError:
            print("Formato inválido. Usa YYYY-MM-DD o YYYY-MM.")


# Muestra por pantalla una lista de gastos y el total de esa misma lista.
# Si no hay resultados, avisa al usuario en lugar de imprimir nada.
def mostrar_gastos(gastos):
    if not gastos:
        print("No hay gastos para mostrar.")
        return
    for gasto in gastos:
        fecha = gasto["fecha"] or "sin fecha"
        print(f"- {fecha} | {gasto['concepto']}: {gasto['monto']}")
    print(f"Total: {total_acumulado(gastos):.2f}")


# Menú principal: carga los gastos del CSV en cada vuelta y dirige cada opción
# a las funciones de arriba hasta que el usuario elige salir (opción 6).
def main():
    while True:
        print(
            "\n1. Agregar gasto | 2. Ver gastos | 3. Filtrar por fecha | "
            "4. Filtrar por concepto | 5. Total acumulado | 6. Salir"
        )
        op = input("Elige: ").strip()
        gastos = cargar_gastos()
        if op == "1":
            # Validación de entrada + agregado y guardado en datos/gastos.csv.
            concepto = pedir_texto("Concepto: ")
            monto = pedir_monto()
            fecha = pedir_fecha()
            gastos.append({"fecha": fecha, "concepto": concepto, "monto": monto})
            guardar_gastos(gastos)
            print("Guardado.")
        elif op == "2":
            # Muestra todos los gastos con su total.
            mostrar_gastos(gastos)
        elif op == "3":
            # Filtra por día o mes y muestra el total del subconjunto.
            filtro = pedir_filtro_fecha()
            mostrar_gastos(filtrar_por_fecha(gastos, filtro))
        elif op == "4":
            # Filtra por texto del concepto y muestra el total del subconjunto.
            filtro = pedir_texto("Concepto a buscar: ")
            mostrar_gastos(filtrar_por_concepto(gastos, filtro))
        elif op == "5":
            # Muestra únicamente el total acumulado de todos los gastos.
            print(f"Total acumulado: {total_acumulado(gastos):.2f}")
        elif op == "6":
            break
        else:
            print("Opción inválida.")


# Punto de entrada: ejecuta main() solo cuando el archivo se corre directamente,
# no cuando se importa desde otro módulo.
if __name__ == "__main__":
    main()

