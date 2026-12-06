[README.md](https://github.com/user-attachments/files/35932001/README.md)
# ServiceDesk Lab — Python 01: API REST con FastAPI

Proyecto educativo de InformatOLI / ForoPython. Una API HTTP gestiona incidencias de soporte técnico. Esta primera entrega almacena los datos **solo en memoria**; al reiniciar el proceso se pierden.

## Requisitos

- Python 3.11 o superior.
- Git y un entorno virtual Python (recomendado).

## Preparación

```bash
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -e '.[test]'
```

En PowerShell también puede utilizarse `python -m pip install -e ".[test]"`.

## Ejecutar

```bash
uvicorn servicedesk_lab.api:app --reload
```

Desde el navegador se visita `http://127.0.0.1:8000/docs` para utilizar la documentación interactiva. La aplicación escucha por defecto solo en localhost, un ajuste adecuado para este laboratorio.

## Ejemplos con curl

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/incidencias -H "Content-Type: application/json" -d '{"titulo":"Fallo de VPN","descripcion":"No se establece la conexión desde el portátil."}'
curl http://127.0.0.1:8000/incidencias
curl -X PATCH http://127.0.0.1:8000/incidencias/1/estado -H "Content-Type: application/json" -d '{"estado":"en_curso"}'
```

## Pruebas

```bash
python -m pytest -q
```

Hay siete pruebas: salud, listado vacío, alta y consulta, cambio de estado, recurso ausente, validación e independencia entre instancias.

## Seguridad y límites

- No se implementa autenticación ni control de autorización: no se expone el servicio a Internet ni se usa con datos reales de clientes.
- Los datos residen en memoria y se pierden al reiniciar.
- No existe paginación, auditoría persistente ni base de datos. Estos aspectos se incorporan en otras entregas.
- FastAPI valida las entradas con Pydantic; esto **no** reemplaza la autenticación.

## Fuentes

FastAPI. (s. f.). *First steps*. https://fastapi.tiangolo.com/tutorial/first-steps/

FastAPI. (s. f.). *Testing*. https://fastapi.tiangolo.com/tutorial/testing/

OWASP Foundation. (2023). *OWASP API Security Top 10 – 2023*. https://owasp.org/API-Security/editions/2023/en/0x11-t10/

## Estado de publicación

Código y artículo preparados; pendiente de repositorio público exclusivo y publicación en ForoPython con acceso autorizado. No se afirma que la aplicación esté desplegada públicamente.
