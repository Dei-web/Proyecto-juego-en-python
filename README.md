## Instalación de dependencias

Este proyecto está en desarrollo y utiliza **Python** junto con **uv** como gestor de dependencias y entorno virtual.

### Requisitos previos

- Python **3.12** o superior
- `uv` instalado

Si no tienes `uv`, instálalo con:

#### para instalar uv copias el curl en tu terminal

```md
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### continuas ejecutando

```
uv sync
```

#### y luego ejecutas como tal el juego con

```
uv run main.py
```

## Apartado de arquitectura

#### la arquitectura va a escalar asi de momento

```
├── assets
│   ├── imagenes
│   │   ├── characteres
│   │   │   ├── player
│   │   │   │   ├── walk0.png
│   │   │   │   ├── walk1.png
│   │   │   │   ├── walk2.png
│   │   │   │   ├── walk3.png
│   │   │   │   ├── walk4.png
│   │   │   │   ├── walk5.png
│   │   │   │   └── walk6.png
│   │   │   └── prota
│   │   │       └── Walking_KG_1.png
│   │   └── weapons
│   ├── maps
│   └── sounds
├── core
│   ├── game.py
│   └── settings.py
├── entities
│   ├── personaje.py
│   └── weapon.py
├── graphics
│   └── spritesheet.py
├── main.py
├── pyproject.toml
├── README.md
├── systems
│   ├── animations.py
│   └── collision.py
├── utils
│   ├── imagen_utils.py
│   └── loader.py
└── uv.lock

14 directories, 21 files
╭─dei@dei ~/pythonPygame ‹main●›
╰─$

```

### chao pronto estara listo de momento a programar
