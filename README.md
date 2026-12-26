# Nuwek KPI Challenge

## Descripción

Reto técnico para practicante de Desarrollo y Datos
de Grupo Nuwek.

El proyecto procesa información comercial, limpia
los registros, almacena los datos en SQLite y
permite consultar indicadores mediante una API REST.

## 1. Tecnologías utilizadas

- Python
- Pandas
- Flask
- SQLite
- Git y GitHub
- Visual Studio Code

## 2. Instalación del proyecto

Clonar el repositorio:

```bash
git clone https://github.com/LizAvalos28/nuwek-kpi-challenge.git
cd nuwek-kpi-challenge
git checkout feature/kpi-api
```

Crear un entorno virtual e instalar dependencias
desde PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Configuración de la base de datos

Se utiliza SQLite porque no requiere instalar
ni configurar un servidor adicional.

La base de datos se genera automáticamente en
database/ventas.db y contiene la tabla ventas.

Campos:

- id_venta
- fecha
- vendedor
- region
- producto
- monto
- estatus

## 4. Importación y procesamiento de datos

Crear la carpeta data si no existe y colocar
dentro el archivo ventas.csv proporcionado por Nuwek.

El CSV original no se publica en GitHub como
medida preventiva de privacidad.

Ejecutar:

```powershell
.\venv\Scripts\python.exe limpieza.py
```

Resultados obtenidos:

| Concepto | Registros |
|---|---:|
| Originales | 218 |
| Inválidos | 15 |
| Duplicados eliminados | 18 |
| Válidos | 185 |

## 5. Ejecución de la aplicación

```powershell
.\venv\Scripts\python.exe app.py
```

El servidor estará disponible en:

http://127.0.0.1:5000

## 6. Pruebas del endpoint

Método: GET

Ruta: /api/ventas/resumen

Consulta general:

```bash
curl.exe "http://127.0.0.1:5000/api/ventas/resumen"
```

Consulta por periodo:

```bash
curl.exe "http://127.0.0.1:5000/api/ventas/resumen?fecha_inicio=2026-01-01&fecha_fin=2026-03-31"
```

Los parámetros son opcionales y el rango es inclusivo.

La API devuelve el monto total, número de ventas
cerradas y ventas agrupadas por región, ordenadas
de mayor a menor.

Resultados generales:

- Ventas cerradas: 106
- Monto total: 4757842.10

Resultados de enero a marzo de 2026:

- Ventas cerradas: 48
- Monto total: 2109299.23

Manejo de respuestas:

- HTTP 200: consulta exitosa.
- HTTP 400: parámetros de fecha inválidos.
- HTTP 500: error interno sin exponer información sensible.

Si no existen ventas en el periodo, se devuelve
un total de cero, cero ventas y una lista vacía.

## 7. Problemas encontrados y decisiones tomadas

- Se encontraron fechas en diferentes formatos.
  Se normalizaron al formato YYYY-MM-DD.
- Se eliminaron registros con fechas inválidas.
- Se eliminaron símbolos monetarios y espacios
  de los montos.
- Se normalizaron los separadores decimales.
- Se descartaron montos negativos, vacíos o inválidos.
- Se descartaron registros con regiones vacías.
- Se conservaron registros con vendedores vacíos.
- Se normalizaron regiones y estatus.
- Se eliminaron duplicados mediante id_venta.
- Se utilizó UTF-8 para conservar los acentos.

Primero se normalizaron los datos, después se
descartaron los inválidos y finalmente se
eliminaron los duplicados.

## 8. Seguridad y manejo de API Key

Guardaría la API Key en una variable de entorno
o en un gestor de secretos.

Durante el desarrollo podría utilizar un archivo
.env excluido mediante .gitignore.

Nunca almacenaría credenciales directamente en
el código fuente, README, repositorio público
ni registros de ejecución.

La API utiliza consultas SQL parametrizadas
y no expone trazas internas al cliente.

## 9. Integración con un SaaS

- Utilizaría las APIs oficiales del SaaS.
- Implementaría una integración mediante HTTPS.
- Usaría autenticación con API Key u OAuth 2.0.
- Aplicaría permisos mínimos necesarios.
- Validaría los datos intercambiados.
- Configuraría tiempos de espera y reintentos.
- Realizaría pruebas en un entorno separado.
- Evitaría modificar directamente su base de datos.
- Monitorearía errores sin registrar credenciales.

## 10. Herramientas de inteligencia artificial

Se utilizó ChatGPT de OpenAI como apoyo para
la planificación, generación de código,
resolución de errores y documentación.

La aplicación fue ejecutada y sus principales
funcionalidades fueron verificadas localmente
mediante pruebas manuales.

## Alcance

El proyecto está orientado a una práctica técnica.
No incluye interfaz gráfica, autenticación,
despliegue ni pruebas automatizadas.