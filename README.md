# Student API REST

API REST desarrollada con Flask y SQLite para la gestión de estudiantes.

## Tecnologías utilizadas

- Python
- Flask
- SQLite
- SQLAlchemy

---

# Instalación

## Clonar repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

## Entrar a la carpeta

```bash
cd student_api
```

## Crear entorno virtual

```bash
python -m venv venv
```

## Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar proyecto

```bash
python main.py
```

---

# Endpoints

## Crear estudiante

POST `/students`

## Obtener estudiantes

GET `/students`

## Obtener estudiante por ID

GET `/students/<id>`

## Actualizar estudiante

PUT `/students/<id>`

## Eliminar estudiante

DELETE `/students/<id>`

## Inserción masiva

POST `/students/bulk`

## Promedio de notas

GET `/students/average`

## Tabla HTML

GET `/students/table`