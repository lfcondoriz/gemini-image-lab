# Gemini Image Lab

Experimentos con generación de imágenes usando Gemini y Python.

## Requisitos

- Python 3.14+
- uv instalado

Instalar uv:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
````

Verificar instalación:

```bash
uv --version
```

---

# Clonar el proyecto

```bash
git clone <URL_DEL_REPO>
cd gemini-image-lab
```

---

# Configurar variables de entorno

Crear archivo `.env`:

```env
GEMINI_API_KEY=tu_api_key
```

También podés copiar el ejemplo:

```bash
cp .env.example .env
```

---

# Instalar dependencias

```bash
uv sync
```

Esto crea automáticamente:

* `.venv`
* dependencias del proyecto
* entorno reproducible usando `uv.lock`

---

# Ejecutar el proyecto

```bash
uv run python -m gemini_image_lab
```

---

# Comandos útiles

Agregar paquetes:

```bash
uv add requests
```

Eliminar paquetes:

```bash
uv remove requests
```

Sincronizar dependencias:

```bash
uv sync
```

Ver paquetes instalados:

```bash
uv pip list
```

Ejecutar scripts:

```bash
uv run python script.py
```

---

# Importante

Con `uv` NO necesitás activar manualmente el entorno virtual.

No hace falta usar:

```bash
source .venv/bin/activate
```

`uv run` maneja automáticamente el entorno virtual del proyecto.

---

# Estructura del proyecto

```text
gemini-image-lab/
├── .env
├── .env.example
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
├── docs/
├── gemini_image_lab/
└── images/
```

---

# Tecnologías

* Python
* uv
* Google Gemini API
* google-genai
* Pillow

---
