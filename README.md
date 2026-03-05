# 💰 Rastreador de Gastos Personal

Aplicación CLI para registrar y analizar gastos personales. Guarda todo en CSV y genera reportes con estadísticas usando Pandas.

## 📸 Demo

```
===================================
  💰 RASTREADOR DE GASTOS
===================================
  1. Agregar gasto
  2. Ver reporte del mes
  3. Salir

  ➕ NUEVO GASTO
  Descripción: Tacos de canasta
  Elige categoría: 1 (Comida)
  Monto ($): 85
  ✅ Gasto registrado: Tacos de canasta — $85.00 (Comida)

==================================================
  💰 REPORTE — ENERO 2025
==================================================
  Total del mes:    $3,240.00
  Número de gastos: 12
  Gasto promedio:   $270.00

  📂 POR CATEGORÍA:
  ╭──────────────────┬───────────┬──────────╮
  │ categoria        │ Total ($) │ # Gastos │
  ├──────────────────┼───────────┼──────────┤
  │ Comida           │   1200.00 │        5 │
  │ Transporte       │    850.00 │        3 │
  │ Entretenimiento  │    680.00 │        2 │
  ╰──────────────────┴───────────┴──────────╯
```

## ⚙️ Instalación

```bash
git clone https://github.com/Balente15/rastreador-gastos
cd rastreador-gastos
pip install pandas tabulate
```

## 🚀 Uso

```bash
# Menú interactivo
python gastos.py

# Solo ver el reporte
python gastos.py --reporte
```

## 🛠️ Tecnologías

- Python 3.x
- `pandas` — almacenamiento y análisis de datos
- `tabulate` — tablas en terminal
- CSV como base de datos local

## 👤 Autor

Luis — [github.com/Balente15](https://github.com/Balente15)
