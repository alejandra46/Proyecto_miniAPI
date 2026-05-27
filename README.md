# Proyecto: Student Card API

Mini API desarrollada con FastAPI para consultar, registrar y filtrar estudiantes.

## Tecnologías utilizadas

- Python
- FastAPI
- Uvicorn
- Pydantic

---

# Instalación del proyecto

## 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

## 2. Entrar a la carpeta

```bash
cd student-card-api
```

## 3. Crear entorno virtual

```bash
python -m venv venv
```

## 4. Activar entorno virtual

### Windows

```bash
.\venv\Scripts\Activate.ps1
```

### Linux/Mac

```bash
source venv/bin/activate
```

## 5. Instalar dependencias

```bash
pip install fastapi uvicorn email-validator
```

---

# Ejecutar el servidor

```bash
uvicorn main:app --reload
```

---

# Documentación Swagger

Abrir en el navegador:

```bash
http://127.0.0.1:8000/docs
```

---

# Endpoints disponibles

## GET /students/{id}

Consultar un estudiante por ID.

### Ejemplo

```bash
GET /students/1
```

---

## POST /students

Registrar un nuevo estudiante.

### Body JSON

```json
{
  "name": "Carlos Pérez",
  "email": "carlos.perez@email.com",
  "program": "Gestión de Redes de Datos",
  "active": true
}
```

---

## GET /students?active=true

Listar estudiantes activos.

### Ejemplo

```bash
GET /students?active=true
```

---

# Respuestas HTTP utilizadas

- 200 OK
- 201 Created
- 404 Not Found
- 422 Validation Error



