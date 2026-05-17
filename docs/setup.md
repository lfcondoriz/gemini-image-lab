# Setup del proyecto (WSL + pyenv + uv)

Este documento explica cómo configurar el entorno de desarrollo para `gemini-image-lab`.

---

## 1. Requisitos

- WSL (Linux)
- git
- curl
- pyenv instalado
- Python >= 3.14 (gestionado con pyenv)

---

## 2. Instalar uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
````

Agregar al PATH:

```bash
source $HOME/.local/bin/env
```

Verificar:

```bash
uv --version
```

---

## 3. Instalar Python con pyenv

Instalar Python 3.14:

```bash
pyenv install 3.14.0
```

---

## 4. Configurar Python del proyecto

Dentro del repo:

```bash
cd gemini-image-lab
pyenv local 3.14.0
```

Verificar:

```bash
python --version
```

---

## 5. Crear entorno virtual

```bash
uv venv
```

---

## 6. Activar entorno

```bash
source .venv/bin/activate
```

---

## 7. Instalar dependencias (tool)
Nueva version:
```bash
uv add git+https://github.com/dnvriend/gemini-nano-banana-tool.git
``` 
Eso:

- instala el paquete
- actualiza pyproject.toml
- actualiza uv.lock

Version anterior:
```bash
uv pip install git+https://github.com/dnvriend/gemini-nano-banana-tool.git
```

---

## 8. Verificar instalación

```bash
gemini-nano-banana-tool --help
```

---

## 9. Estructura final del proyecto

```text
gemini-image-lab/
│
├── .venv/
├── app/
├── images/
├── docs/
│   └── setup.md
├── README.md
└── .gitignore
```
