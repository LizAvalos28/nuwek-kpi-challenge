import pandas as pd
import sqlite3
from datetime import datetime
from pathlib import Path
import math

BASE = Path(__file__).resolve().parent


def limpiar_fecha(valor):
    for formato in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S",
                    "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(
                valor.strip(), formato
            ).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def limpiar_monto(valor):
    valor = valor.replace("$", "").replace(" ", "")

    if "," in valor and "." in valor:
        valor = valor.replace(",", "")
    elif "," in valor:
        valor = valor.replace(",", ".")

    try:
        monto = float(valor)
        if math.isfinite(monto) and monto >= 0:
            return monto
    except ValueError:
        pass

    return None


def procesar_ventas():
    df = pd.read_csv(
        BASE / "data" / "ventas.csv",
        encoding="utf-8",
        dtype=str,
        keep_default_na=False
    )

    originales = len(df)

    for columna in df.columns:
        df[columna] = df[columna].str.strip()

    df["fecha"] = df["fecha"].apply(limpiar_fecha)
    df["monto"] = df["monto"].apply(limpiar_monto)
    df["region"] = df["region"].str.title()

    df["estatus"] = df["estatus"].str.lower().replace({
        "cerrado": "cerrada",
        "abierto": "abierta",
        "cancelado": "cancelada"
    })

    df = df.dropna(subset=["fecha", "monto"])
    df = df[df["region"] != ""]

    invalidos = originales - len(df)

    antes = len(df)
    df = df.drop_duplicates(subset=["id_venta"])
    duplicados = antes - len(df)

    carpeta = BASE / "database"
    carpeta.mkdir(exist_ok=True)

    with sqlite3.connect(carpeta / "ventas.db") as conexion:
        df.to_sql(
            "ventas",
            conexion,
            if_exists="replace",
            index=False
        )

    print("Registros originales:", originales)
    print("Registros invalidos:", invalidos)
    print("Duplicados eliminados:", duplicados)
    print("Registros validos:", len(df))
    print("Base de datos creada correctamente.")


if __name__ == "__main__":
    procesar_ventas()