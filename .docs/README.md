# Pollinations.ai Prompt Enhancer

<div align="center">

![Version](https://img.shields.io/badge/Version-2.5.0-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=for-the-badge)

**Una aplicación de escritorio segura y robusta para mejorar prompts de texto utilizando la API de Pollinations.ai**

[Características](#características) • [Instalación](#instalación) • [Uso](#uso) • [Documentación](.docs/)

</div>

---

## Acerca del Proyecto

Pollinations.ai Prompt Enhancer es una herramienta de escritorio diseñada para ayudarte a crear prompts profesionales y efectivos para modelos de IA. La aplicación utiliza técnicas avanzadas de ingeniería de prompts para transformar instrucciones simples en prompts detallados y optimizados.

### Características Principales

| Característica | Descripción |
|----------------|-------------|
| **UI Dinámica** | La interfaz se genera dinámicamente desde un archivo JSON externo, permitiendo personalización sin código |
| **Cliente API Seguro** | Validación de certificados SSL y gestión segura de tokens |
| **Manejo de Errores** | Sistema robusto para gestionar problemas de red y API |
| **Llamadas Asíncronas** | Uso de thread pool para mantener la GUI receptiva |
| **Historial de Conversaciones** | Persistencia local de prompts mejorados |
| **Sistema de Presets** | Configuraciones guardables y reutilizables |
| **Exportación** | Guarda conversaciones en formatos TXT o Markdown |

---

## Instalación

### Prerrequisitos

- **Python 3.10 o superior**
- **Windows 10/11** (el proyecto está optimizado para Windows)
- **Token de API de Pollinations.ai** ([Obtener token](https://pollinations.ai/))

### Pasos de Instalación

1. **Clona o descarga el proyecto:**
   ```bash
   git clone https://github.com/diegoalgg88/Enhance-Prompts-Pollinations.git
   cd Enhance-Prompts-Pollinations
   ```

2. **Configura el token de API:**
   Crea un archivo `.env` en la raíz del proyecto:
   ```env
   API_TOKEN=tu-token-de-api-aqui
   ```

3. **Ejecuta el script de configuración:**
   ```bash
   python setup.py
   ```

4. **Inicia la aplicación:**
   Haz doble clic en `run.bat` o ejecuta:
   ```bash
   run.bat
   ```

> **Nota:** El script `run.bat` solicita permisos de administrador automáticamente.

---

## Uso

### Interfaz de Usuario

```
┌─────────────────────────────────────────────────────────────────────┐
│ Pollinations.ai Prompt Enhancer v2.5.0                              │
├─────────────────────────────────────────────────────────────────────┤
│ ┌─────────────────────────┐ ┌─────────────────────────────────────┐ │
│ │ Presets (Configuraciones)│ │ Historial de Conversación           │ │
│ │ ▼ Default               │ │                                     │ │
│ │ [Cargar][Guardar][Borrar]│ │ >>> Mejorado: [prompt aquí]         │ │
│ ├─────────────────────────┤ │                                     │ │
│ │ Habilidades de          │ │ >>> Original: [prompt original]     │ │
│ │ Ingeniería              │ │                                     │ │
│ │ [Todos] [Ninguno]       │ │                                     │ │
│ │ ☑ Sin Cortesía          │ └─────────────────────────────────────┘ │
│ │ ☑ Sentencias Afirmativas│ ┌─────────────────────────────────────┐ │
│ │ ☑ Integrar Audiencia    │ │ Entrada de Prompt                   │ │
│ │ ...                     │ │ [Área de texto para escribir...]    │ │
│ ├─────────────────────────┤ │ [Mejorar Prompt][Copiar Resultado]  │
│ │ Insertar Frases         │ └─────────────────────────────────────┘ │
│ │ [Todos] [Ninguno]       │ ┌─────────────────────────────────────┐ │
│ │ ☐ Paso a Paso           │ │ Estado: Listo                       │ │
│ │ ☐ Propina ($200)        │ └─────────────────────────────────────┘ │
│ │ ...                     │                                         │
│ └─────────────────────────┘                                         │
└─────────────────────────────────────────────────────────────────────┘
```

### Atajos de Teclado

| Atajo | Acción |
|-------|--------|
| `Ctrl + Enter` | Mejorar prompt |
| `Ctrl + C` (en selección) | Copiar texto seleccionado |

---

## Categorías de Prompts

La aplicación incluye las siguientes categorías de mejora:

| Categoría | Descripción |
|-----------|-------------|
| **General** | Mejora universal para cualquier tipo de prompt |
| **Image** | Optimizado para generación de imágenes (Midjourney, DALL-E) |
| **Coding** | Especializado para programación y desarrollo |
| **New Project** | Planificación y estructuración de proyectos |
| **Python Programmer** | Enfocado en Python y sus mejores prácticas |
| **VS Code Expert** | Configuraciones y extensiones de VS Code |
| **Meta-Orchestrator** | Detección automática de dominio |

---

## Contribuciones

Las contribuciones son bienvenidas. Por favor lee nuestra guía de [CONTRIBUTING](.docs/CONTRIBUTING.md) para más detalles.

---

## Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](.docs/LICENSE) para más detalles.

---

## Autor

**Diego Gonzalez**
- Email: diegoalgg88@gmail.com
- GitHub: [@diegoalgg88](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations)

---

<div align="center">
Hecho con ❤️ por Diego Gonzalez
</div>
