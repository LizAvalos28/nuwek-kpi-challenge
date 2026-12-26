from flask import Flask, jsonify, request
import sqlite3
from datetime import date
from pathlib import Path
import re

app = Flask(__name__)

DB = Path(__file__).resolve().parent / "database" / "ventas.db"


def validar_fecha(valor):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", valor):
        raise ValueError("Formato incorrecto")
    return date.fromisoformat(valor)


@app.route("/api/ventas/resumen", methods=["GET"])
def resumen_ventas():
    inicio = request.args.get("fecha_inicio")
    fin = request.args.get("fecha_fin")

    try:
        if inicio is not None:
            validar_fecha(inicio)

        if fin is not None:
            validar_fecha(fin)

        if inicio and fin and inicio > fin:
            return jsonify({
                "error": "La fecha inicial es posterior a la final"
            }), 400

    except ValueError:
        return jsonify({
            "error": "Fecha invalida. Usa YYYY-MM-DD"
        }), 400

    condiciones = ["estatus = ?"]
    parametros = ["cerrada"]

    if inicio:
        condiciones.append("fecha >= ?")
        parametros.append(inicio)

    if fin:
        condiciones.append("fecha <= ?")
        parametros.append(fin)

    filtro = " AND ".join(condiciones)

    try:
        with sqlite3.connect(DB) as conexion:
            conexion.row_factory = sqlite3.Row

            resumen = conexion.execute(
                f"""
                SELECT COALESCE(SUM(monto), 0) AS total,
                       COUNT(*) AS cantidad
                FROM ventas
                WHERE {filtro}
                """, parametros
            ).fetchone()

            regiones = conexion.execute(
                f"""
                SELECT region, ROUND(SUM(monto), 2) AS total
                FROM ventas
                WHERE {filtro}
                GROUP BY region
                ORDER BY total DESC
                """, parametros
            ).fetchall()

        return jsonify({
            "total_ventas": round(resumen["total"], 2),
            "numero_ventas": resumen["cantidad"],
            "por_region": [dict(fila) for fila in regiones]
        })

    except sqlite3.Error:
        app.logger.exception("Error de base de datos")
        return jsonify({
            "error": "Error interno del servidor"
        }), 500


if __name__ == "__main__":
    app.run(debug=False)