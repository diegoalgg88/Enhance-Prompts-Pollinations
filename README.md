# Pollinations.ai Prompt Enhancer

Un programa con interfaz gráfica de usuario (GUI) segura y robusta para mejorar prompts de texto utilizando la API de Pollinations.ai, con una interfaz de usuario dinámica basada en un archivo JSON externo.

## Características

*   **UI Dinámica:** La interfaz se genera dinámicamente a partir de un archivo `prompts.json`, permitiendo una fácil personalización de las categorías de prompts.
*   **Cliente de API Seguro:** La aplicación utiliza un cliente de API seguro que valida los certificados SSL y carga el token de la API desde un archivo `.env`.
*   **Manejo de Errores Robusto:** La aplicación cuenta con un sólido manejo de errores para gestionar problemas de red, errores de la API y otros eventos inesperados.
*   **Llamadas Asíncronas a la API:** La aplicación utiliza un grupo de hilos (thread pool) para realizar llamadas asíncronas a la API, asegurando que la GUI permanezca receptiva.
*   **Gestión de Historial y Conversación:** La aplicación mantiene un historial de los prompts mejorados y las conversaciones para cada categoría.
*   **Exportar y Copiar:** Permite exportar conversaciones y copiar los prompts mejorados al portapapeles.
*   **Inicio Maximizado:** La ventana de la aplicación se inicia maximizada para una mejor experiencia de usuario.

## Autor

*   **Creado por:** Diego Gonzalez
*   **Contacto:** diegoalgg88@gmail.com

## Instalación y Configuración

Sigue estos pasos para configurar el entorno de la aplicación.

### 1. Prerrequisitos

*   Tener Python 3 instalado.

### 2. Configurar el Token de API

Antes de ejecutar la configuración, debes proporcionar tu token de API de Pollinations.ai.

1.  En la raíz del proyecto, crea un archivo llamado `.env`.
2.  Abre el archivo `.env` y añade tu token de la siguiente manera:

    ```
    API_TOKEN=tu-token-de-api-aqui
    ```

### 3. Ejecutar el Script de Configuración

He creado un script para automatizar la creación del entorno virtual y la instalación de dependencias.

1.  Abre una terminal en el directorio raíz del proyecto.
2.  Ejecuta el siguiente comando:

    ```
    python setup.py
    ```

    Este script creará una carpeta `.venv` con el entorno virtual e instalará todas las librerías necesarias que se encuentran en `project/requirements.txt`.

## Uso

Para ejecutar la aplicación, simplemente haz doble clic en el archivo `run.bat` que se encuentra en el directorio raíz del proyecto.

Este script se encargará de:

1.  Solicitar permisos de administrador (necesarios para una correcta ejecución).
2.  Activar el entorno virtual correcto.
3.  Iniciar la aplicación.

## Estructura del Proyecto

El proyecto está organizado en varios directorios y módulos para mantener el código limpio y escalable.

-   `.env`: Archivo con variables de entorno (API tokens) - **NO se incluye en el repositorio**
-   `.env.example`: Template para configurar las variables de entorno
-   `.gitignore`: Archivos y directorios ignorados por Git (seguridad y limpieza)
-   `setup.py`: Script que automatiza la creación del entorno virtual y instalación de dependencias
-   `run.bat`: Script ejecutable para Windows que inicia la aplicación con privilegios de administrador
-   `main.py`: Punto de entrada principal que inicia la aplicación
-   `requirements.txt`: Lista de las librerías de Python necesarias
-   `config.ini`: Configuración general de la aplicación (API, interfaz, seguridad)
-   `clean_python_cache_simple.py`: Utilidad para limpiar cache de Python
-   `config/`: Módulo de configuración
    -   `config_manager.py`: Gestiona la configuración de la aplicación
    -   `prompts.json`: Archivo JSON que define dinámicamente las categorías de prompts
-   `core/`: Lógica principal de la aplicación
    -   `api_client.py`: Cliente seguro para la comunicación con la API de Pollinations.ai
    -   `gui.py`: Interfaz gráfica de usuario completa con Tkinter
-   `utils/`: Utilidades transversales
    -   `logger.py`: Sistema de logging para eventos y errores
    -   `preset_manager.py`: Gestión de presets de usuario
    -   `prompt_history.py`: Gestión del historial de prompts
-   `tests/`: Suite de pruebas completa
    -   `test_comprehensive.py`: Pruebas integrales
    -   `test_unit.py`: Pruebas unitarias
    -   `verify_presets.py`: Verificación de presets
    -   `verify_skills.py`: Verificación de skills
-   `.docs/`: Documentación completa del proyecto
-   `logs/`: Directorio para logs (creado dinámicamente)

A continuación, se muestra una representación gráfica de la estructura actual:

```
Enhance_Prompt/
├── .env                    # Variables de entorno (ignorado por git)
├── .env.example           # Template de configuración
├── .gitignore             # Archivos ignorados
├── run.bat                # Script de ejecución Windows
├── setup.py               # Configuración del entorno
├── README.md              # Documentación principal
├── GUIA_DE_USO.md         # Guía de uso en español
├── main.py                # Punto de entrada
├── requirements.txt       # Dependencias Python
├── config.ini             # Configuración aplicación
├── clean_python_cache_simple.py  # Utilidad limpieza
├── config/                # Configuración
│   ├── __init__.py
│   ├── config_manager.py
│   └── prompts.json
├── core/                  # Lógica principal
│   ├── __init__.py
│   ├── api_client.py
│   └── gui.py
├── utils/                 # Utilidades
│   ├── __init__.py
│   ├── logger.py
│   ├── preset_manager.py
│   └── prompt_history.py
├── tests/                 # Pruebas
│   ├── test_comprehensive.py
│   ├── test_unit.py
│   ├── verify_presets.py
│   └── verify_skills.py
├── .docs/                 # Documentación completa
└── logs/                  # Logs (dinámico)
```

## Contribuciones

Por favor, lee [CONTRIBUTING.md](docs/CONTRIBUTING.md) para más detalles sobre nuestro código de conducta y el proceso para enviarnos pull requests.

## Licencia

Este proyecto está bajo la Licencia MIT - consulta el archivo [LICENSE](docs/LICENSE) para más detalles.