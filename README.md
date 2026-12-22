<div align="center">

# 💸 Control de Gastos Diarios

Script en consola hecho en **Python** para registrar, mostrar y consultar gastos diarios con persistencia en **CSV**.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/Storage-CSV-2E7D32?style=for-the-badge)
![CLI](https://img.shields.io/badge/Interface-CLI-181717?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-En%20desarrollo-0EA5E9?style=for-the-badge)

</div>

---

## ✨ Características

- Menú interactivo en terminal para agregar gastos (`concepto` y `monto`) y listarlos.
- Lectura y escritura automática en `gastos.csv` (crea el archivo y su cabecera si aún no existe).
- Código modularizado con `cargar_gastos()`, `agregar_gasto()` y `main()`.

## 📁 Estructura del proyecto

```text
control-de-gastos-diarios/
├── .gitignore
├── README.md
└── gastos.py
