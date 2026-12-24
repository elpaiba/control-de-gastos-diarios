<div align="center">

# 💸 Control de Gastos Diarios

Script en consola hecho en **Python** para registrar, mostrar, filtrar y totalizar gastos diarios con persistencia en **CSV**.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/Storage-CSV-2E7D32?style=for-the-badge)
![CLI](https://img.shields.io/badge/Interface-CLI-181717?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-En%20desarrollo-0EA5E9?style=for-the-badge)

</div>

---

## ✨ Características

- Menú interactivo en terminal para agregar, ver, filtrar y totalizar gastos.
- Validación de entradas: concepto no vacío y monto numérico positivo.
- Registro con fecha (`YYYY-MM-DD`), filtros por día o mes y por concepto, y total acumulado.
- Lectura y escritura automática en `datos/gastos.csv` (crea la carpeta y el archivo si aún no existen).
- Código modularizado y comentado; la ruta del CSV está definida al inicio de `gastos.py` (`RUTA_DATOS` y `ARCHIVO`).

## 📁 Estructura del proyecto

```text
control-de-gastos-diarios/
├── .gitignore
├── README.md
├── datos/
│   ├── .gitkeep
│   └── gastos.csv   (se genera al registrar el primer gasto; ignorada por Git)
└── gastos.py
```

## 🚀 Cómo usar

1. Clona el repositorio.
2. Abre la carpeta en VS Code o tu editor favorito.
3. Ejecuta `gastos.py` directamente o con `python3 gastos.py`.

## Opciones del menú

1. **Agregar gasto**: pide concepto (no vacío), monto (número positivo) y fecha en formato `YYYY-MM-DD` (Enter para usar hoy).
2. **Ver gastos**: muestra todos los registros y el total.
3. **Filtrar por fecha**: por día (`YYYY-MM-DD`) o mes (`YYYY-MM`), mostrando el total de los resultados.
4. **Filtrar por concepto**: búsqueda parcial sin distinguir mayúsculas, con su total.
5. **Total acumulado**: suma de todos los gastos.
6. **Salir**.

> El archivo `datos/gastos.csv` está ignorado por Git (como antes `gastos.csv`) para no subir datos personales al repositorio.
