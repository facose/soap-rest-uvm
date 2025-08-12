# Comercializadora del Bajío API

API REST desarrollada con FastAPI para la gestión de productos.

## Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <repository-url>
   cd soap-rest
   ```

2. **Crear y activar entorno virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En macOS/Linux
   # venv\Scripts\activate   # En Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install fastapi uvicorn 'sqlalchemy[asyncio]' aiosqlite
   ```

## Ejecutar el proyecto

```bash
uvicorn main:app --reload
```

El servidor estará disponible en: http://127.0.0.1:8000

## Endpoints disponibles

- **GET /** - Página de bienvenida
- **GET /productos** - Obtener todos los productos
- **GET /productos/{id}** - Obtener un producto específico
- **POST /productos** - Crear un nuevo producto
- **PUT /productos/{id}** - Actualizar un producto existente
- **DELETE /productos/{id}** - Eliminar un producto
- **GET /docs** - Documentación automática de la API

## Estructura del proyecto

```
├── main.py          # Aplicación principal FastAPI
├── models.py        # Modelos SQLAlchemy y Pydantic
├── database.py      # Configuración de base de datos
├── requirements.txt # Dependencias
└── README.md       # Este archivo
```

## Ejemplo de uso

**Crear un producto:**
```bash
curl -X POST "http://127.0.0.1:8000/productos" \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "nombre": "Producto ejemplo", "precio": 99.99}'
```

**Ver todos los productos:**
```bash
curl http://127.0.0.1:8000/productos
```

**Ver un producto específico:**
```bash
curl http://127.0.0.1:8000/productos/1
```

**Actualizar un producto:**
```bash
curl -X PUT "http://127.0.0.1:8000/productos/1" \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "nombre": "Producto actualizado", "precio": 149.99}'
```

**Eliminar un producto:**
```bash
curl -X DELETE "http://127.0.0.1:8000/productos/1"
```
