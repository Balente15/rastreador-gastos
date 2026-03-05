"""
💰 Rastreador de Gastos Personal
Autor: Luis (github.com/Balente15)

Registra tus gastos desde la terminal y genera reportes
con estadísticas y resumen por categoría usando Pandas.

Uso:
    python gastos.py              → Menú interactivo
    python gastos.py --reporte    → Ver reporte del mes

Requiere:
    pip install pandas tabulate
"""

import pandas as pd
import os
from datetime import datetime
from tabulate import tabulate


ARCHIVO = "mis_gastos.csv"
CATEGORIAS = ["Comida", "Transporte", "Entretenimiento", "Salud", "Ropa", "Servicios", "Otros"]


def cargar_gastos() -> pd.DataFrame:
    """Carga los gastos existentes o crea un DataFrame vacío."""
    if os.path.exists(ARCHIVO):
        return pd.read_csv(ARCHIVO, parse_dates=["fecha"])
    
    return pd.DataFrame(columns=["fecha", "descripcion", "categoria", "monto"])


def guardar_gastos(df: pd.DataFrame):
    """Guarda los gastos en el archivo CSV."""
    df.to_csv(ARCHIVO, index=False)


def agregar_gasto(df: pd.DataFrame) -> pd.DataFrame:
    """Pide datos al usuario y agrega un nuevo gasto."""
    print("\n  ➕ NUEVO GASTO")
    print("-" * 30)

    descripcion = input("  Descripción: ").strip()
    if not descripcion:
        print("  ❌ La descripción no puede estar vacía.")
        return df

    print("  Categorías:")
    for i, cat in enumerate(CATEGORIAS, 1):
        print(f"    {i}. {cat}")

    while True:
        try:
            opcion = int(input("  Elige categoría (número): "))
            if 1 <= opcion <= len(CATEGORIAS):
                categoria = CATEGORIAS[opcion - 1]
                break
            print("  ❌ Opción inválida.")
        except ValueError:
            print("  ❌ Ingresa un número.")

    while True:
        try:
            monto = float(input("  Monto ($): "))
            if monto > 0:
                break
            print("  ❌ El monto debe ser mayor a 0.")
        except ValueError:
            print("  ❌ Ingresa un número válido.")

    nuevo = pd.DataFrame([{
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "descripcion": descripcion,
        "categoria": categoria,
        "monto": monto
    }])

    df = pd.concat([df, nuevo], ignore_index=True)
    guardar_gastos(df)
    print(f"\n  ✅ Gasto registrado: {descripcion} — ${monto:.2f} ({categoria})")
    return df


def ver_reporte(df: pd.DataFrame):
    """Genera un reporte con estadísticas de gastos."""
    if df.empty:
        print("\n  ℹ️  No hay gastos registrados aún.")
        return

    df["fecha"] = pd.to_datetime(df["fecha"])
    mes_actual = datetime.now().month
    anio_actual = datetime.now().year
    df_mes = df[(df["fecha"].dt.month == mes_actual) & (df["fecha"].dt.year == anio_actual)]

    print("\n" + "=" * 50)
    print(f"  💰 REPORTE — {datetime.now().strftime('%B %Y').upper()}")
    print("=" * 50)
    print(f"  Total del mes:    ${df_mes['monto'].sum():,.2f}")
    print(f"  Número de gastos: {len(df_mes)}")
    print(f"  Gasto promedio:   ${df_mes['monto'].mean():.2f}" if not df_mes.empty else "")
    print(f"  Gasto mayor:      ${df_mes['monto'].max():.2f}" if not df_mes.empty else "")

    print("\n  📂 POR CATEGORÍA:")
    resumen = df_mes.groupby("categoria")["monto"].agg(["sum", "count"]).round(2)
    resumen.columns = ["Total ($)", "# Gastos"]
    resumen = resumen.sort_values("Total ($)", ascending=False)
    print(tabulate(resumen, headers="keys", tablefmt="rounded_outline"))

    print("\n  📋 ÚLTIMOS 5 GASTOS:")
    ultimos = df.tail(5)[["fecha", "descripcion", "categoria", "monto"]].copy()
    ultimos["monto"] = ultimos["monto"].apply(lambda x: f"${x:.2f}")
    print(tabulate(ultimos, headers=["Fecha", "Descripción", "Categoría", "Monto"],
                   tablefmt="rounded_outline", showindex=False))


def menu(df: pd.DataFrame):
    """Menú interactivo principal."""
    while True:
        print("\n" + "=" * 35)
        print("  💰 RASTREADOR DE GASTOS")
        print("=" * 35)
        print("  1. Agregar gasto")
        print("  2. Ver reporte del mes")
        print("  3. Salir")
        print("-" * 35)

        opcion = input("  Elige una opción: ").strip()

        if opcion == "1":
            df = agregar_gasto(df)
        elif opcion == "2":
            ver_reporte(df)
        elif opcion == "3":
            print("\n  👋 ¡Hasta luego!\n")
            break
        else:
            print("  ❌ Opción inválida.")


def main():
    import sys
    df = cargar_gastos()

    if "--reporte" in sys.argv:
        ver_reporte(df)
    else:
        menu(df)


if __name__ == "__main__":
    main()
