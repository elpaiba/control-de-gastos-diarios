import csv
from pathlib import Path

ARCHIVO = Path("gastos.csv")

def cargar_gastos():
    if not ARCHIVO.exists():
        return []
    with ARCHIVO.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def agregar_gasto(concepto, monto):
    existe = ARCHIVO.exists()
    with ARCHIVO.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["concepto", "monto"])
        if not existe:
            writer.writeheader()
        writer.writerow({"concepto": concepto, "monto": monto})

def main():
    while True:
        print("\n1. Agregar gasto | 2. Ver gastos | 3. Salir")
        op = input("Elige: ").strip()
        if op == "1":
            concepto = input("Concepto: ").strip()
            monto = input("Monto: ").strip()
            agregar_gasto(concepto, monto)
            print("Guardado.")
        elif op == "2":
            datos = cargar_gastos()
            for fila in datos:
                print(f"- {fila['concepto']}: {fila['monto']}")
        elif op == "3":
            break

if __name__ == "__main__":
    main() 
