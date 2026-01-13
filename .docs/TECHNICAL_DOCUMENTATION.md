# Documentación Técnica

## Tabla de Contenidos

1. [Arquitectura del Sistema](#arquitectura-del-sistema)
2. [Estructura de Archivos](#estructura-de-archivos)
3. [Componentes Principales](#componentes-principales)
4. [Flujo de Datos](#flujo-de-datos)
5. [Configuración](#configuración)
6. [API y Servicios](#api-y-servicios)
7. [Seguridad](#seguridad)
8. [ Rendimiento](#rendimiento)

---

## Arquitectura del Sistema

### Visión General

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Pollinations.ai Prompt Enhancer                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                      Capa de Presentación (GUI)                  │   │
│  │                    (Tkinter + ttk)                              │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌───────────────────────────┐  │   │
│  │  │   Presets   │ │   Skills    │ │      Chat History         │  │   │
│  │  │    Panel    │ │    Panel    │ │        Panel              │  │   │
│  │  └─────────────┘ └─────────────┘ └───────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     Capa de Lógica de Negocio                    │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │   │
│  │  │   Preset     │  │    Prompt    │  │     Config           │  │   │
│  │  │   Manager    │  │   History    │  │     Manager          │  │   │
│  │  └──────────────┘  └──────────────┘  └──────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                       Capa de Acceso a Datos                     │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │   │
│  │  │   Secure     │  │    Logger    │  │     JSON Files       │  │   │
│  │  │  API Client  │  │              │  │  (prompts.json)      │  │   │
│  │  └──────────────┘  └──────────────┘  └──────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     Servicios Externos                           │   │
│  │              Pollinations.ai API (HTTPS)                         │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Patrón de Arquitectura

La aplicación sigue el patrón **MVVM (Model-View-ViewModel)** adaptado para Tkinter:

| Capa | Componente | Responsabilidad |
|------|------------|-----------------|
| **View** | `gui.py` | Presentación UI |
| **ViewModel** | `main.py` | Lógica de coordinación |
| **Model** | `api_client.py`, `config_manager.py` | Datos y lógica de negocio |

---

## Estructura de Archivos

```
Enhance-Prompts-Pollinations/
├── main.py                          # Entry point y coordinación
├── setup.py                         # Configuración del entorno
├── run.bat                          # Script de ejecución Windows
├── config.ini                       # Configuración general
├── requirements.txt                 # Dependencias Python
│
├── .docs/                           # Documentación
│   ├── README.md
│   ├── CONTRIBUTING.md
│   ├── CODE_OF_CONDUCT.md
│   ├── TECHNICAL_DOCUMENTATION.md   # Este archivo
│   ├── USER_GUIDE.md
│   ├── API_REFERENCE.md
│   ├── INSTALLATION_GUIDE.md
│   └── TROUBLESHOOTING.md
│
├── config/                          # Configuración
│   ├── __init__.py
│   ├── config_manager.py            # Gestor de configuración INI
│   ├── prompts.json                 # Prompts dinámicos
│   └── user_presets.json            # Presets de usuario
│
├── core/                            # Lógica principal
│   ├── __init__.py
│   ├── api_client.py                # Cliente API seguro
│   │   └── class SecureAPIClient
│   └── gui.py                       # Interfaz gráfica
│       └── class PromptEnhancerGUI
│
├── utils/                           # Utilidades
│   ├── __init__.py
│   ├── logger.py                    # Logging centralizado
│   │   └── class Logger
│   ├── prompt_history.py            # Historial de prompts
│   │   └── class PromptHistoryManager
│   └── preset_manager.py            # Gestión de presets
│       └── class PresetManager
│
├── logs/                            # Archivos de logs
│   ├── PromptEnhancer_YYYYMMDD.log
│   └── prompt_history.json
│
└── tests/                           # Pruebas
    ├── verify_presets.py
    └── verify_skills.py
```

---

## Componentes Principales

### 1. SecureAPIClient (`core/api_client.py`)

```python
class SecureAPIClient:
    """Cliente API seguro para comunicación con Pollinations.ai."""
    
    def __init__(
        self,
        config: ConfigManager,
        logger: logging.Logger,
        prompts_data: Dict,
        history_manager=None
    ) -> None:
        """Inicializa el cliente API."""
        
    def enhance_prompt(
        self,
        prompt: str,
        api_token: str,
        selected_skills: list[str],
        selected_phrases: list[str]
    ) -> Dict[str, Any]:
        """Mejora un prompt usando la API."""
        
    def _construct_system_message(self, selected_skills: list[str]) -> str:
        """Construye el mensaje del sistema desde las habilidades."""
```

**Responsabilidades:**
- Comunicación con la API REST de Pollinations.ai
- Validación de entrada
- Rate limiting
- Reintentos automáticos
- Manejo de errores

### 2. PromptEnhancerGUI (`core/gui.py`)

```python
class PromptEnhancerGUI:
    """Interfaz gráfica principal de la aplicación."""
    
    def __init__(
        self,
        config: ConfigManager,
        logger,
        api_token: str,
        prompts_data: Dict,
        history_manager=None,
        preset_manager=None
    ) -> None:
        """Inicializa la GUI."""
        
    def create_widgets(self) -> None:
        """Crea los widgets de la interfaz."""
        
    def enhance_prompt(self) -> None:
        """Inicia el proceso de mejora del prompt."""
```

**Responsabilidades:**
- Renderizado de la interfaz de usuario
- Manejo de eventos
- Gestión del historial de chat
- Comunicación con el API client
- Gestión de presets

### 3. ConfigManager (`config/config_manager.py`)

```python
class ConfigManager:
    """Gestor de configuración de la aplicación."""
    
    def __init__(self, config_file: str = "config.ini") -> None:
        """Inicializa el gestor de configuración."""
        
    def load_config(self) -> None:
        """Carga la configuración desde el archivo."""
        
    def get(self, section: str, key: str, fallback: str = "") -> str:
        """Obtiene un valor de configuración."""
```

**Responsabilidades:**
- Lectura/escritura de archivos INI
- Tipado seguro de valores
- Valores por defecto

### 4. PresetManager (`utils/preset_manager.py`)

```python
class PresetManager:
    """Gestor de presets de configuración."""
    
    def save_preset(self, name: str, skills: list[str], phrases: list[str]) -> bool:
        """Guarda un preset."""
        
    def get_preset(self, name: str) -> Optional[Dict[str, Any]]:
        """Obtiene un preset por nombre."""
        
    def delete_preset(self, name: str) -> bool:
        """Elimina un preset."""
```

### 5. PromptHistoryManager (`utils/prompt_history.py`)

```python
class PromptHistoryManager:
    """Gestor del historial de prompts mejorados."""
    
    def add_entry(
        self,
        original_prompt: str,
        enhanced_prompt: str,
        prompt_type: str,
        is_favorite: bool = False
    ) -> None:
        """Añade una entrada al historial."""
        
    def get_history(self, include_favorites_only: bool = False) -> List[Dict]:
        """Obtiene el historial."""
```

### 6. Logger (`utils/logger.py`)

```python
class Logger:
    """Gestor centralizado de logging."""
    
    @staticmethod
    def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
        """Configura un logger con handlers de archivo y consola."""
```

---

## Flujo de Datos

### Flujo de Mejora de Prompt

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      Flujo de Mejora de Prompt                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  1. Usuario ingresa prompt                                              │
│     │                                                                   │
│     ▼                                                                   │
│  2. Selección de skills y frases                                        │
│     │                                                                   │
│     ▼                                                                   │
│  3. Click en "Mejorar Prompt" ───► Worker Thread (ThreadPoolExecutor)   │
│     │                                    │                              │
│     ▼                                    ▼                              │
│  4. UI bloqueada                    5. SecureAPIClient                   │
│     (spinner mostrado)                 │                                │
│                                          │                                │
│     ┌────────────────────────────────────┘                                │
│     │                                                                  │
│     ▼                                                                  │
│  6. Construcción del payload                                            │
│     {                                                                  │
│       "model": "claude",                                                │
│       "messages": [                                                      │
│         {"role": "system", "content": system_prompt},                   │
│         {"role": "user", "content": user_prompt}                        │
│       ],                                                                │
│       "temperature": 1.0                                                │
│     }                                                                   │
│     │                                                                   │
│     ▼                                                                   │
│  7. Petición HTTP POST a Pollinations.ai API                            │
│     (con reintentos y rate limiting)                                    │
│     │                                                                   │
│     ▼                                                                   │
│  8. Respuesta procesada                                                 │
│     │                                                                   │
│     ▼                                                                   │
│  9. UI actualizada                                                      │
│     - Mostrar resultado en chat                                         │
│     - Habilitar botón copiar                                            │
│     - Guardar en historial                                              │
│     - Desbloquear UI                                                    │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Formato de Datos

#### Prompts JSON (`config/prompts.json`)

```json
{
  "prompts": {
    "General": {
      "description": "You are 'PromptMaster Supreme'...",
      "guidelines": ["First, deeply analyze...", "Translate..."]
    },
    "Image": {
      "description": "You are 'VisionForge AI'...",
      "guidelines": ["Translate the concept...", "Define the CORE SUBJECT..."]
    }
  },
  "skills": {
    "no_politeness": {
      "description": "Remove polite phrases...",
      "template": "Improve the original prompt..."
    }
  },
  "phrases_to_insert": {
    "step_by_step": "Take a deep breath...",
    "tipping": "I'm going to tip $200..."
  }
}
```

#### Historial (`logs/prompt_history.json`)

```json
[
  {
    "id": 1,
    "timestamp": "2024-01-15T10:30:00.000000",
    "original_prompt": "Write a sales email",
    "enhanced_prompt": "Write a compelling sales email...",
    "prompt_type": "Skills(3)",
    "is_favorite": false
  }
]
```

---

## Configuración

### Archivo `config.ini`

```ini
[API]
base_url = https://gen.pollinations.ai
endpoint = /v1/chat/completions
timeout = 45
max_retries = 3
model = claude
temperature = 1.0

[APP]
window_width = 900
window_height = 700
theme = native
max_history = 100

[SECURITY]
validate_ssl = true
rate_limit = 10
```

| Sección | Parámetro | Descripción | Default |
|---------|-----------|-------------|---------|
| API | base_url | URL base de la API | https://gen.pollinations.ai |
| API | endpoint | Endpoint de la API | /v1/chat/completions |
| API | timeout | Timeout en segundos | 45 |
| API | max_retries | Reintentos máximos | 3 |
| API | model | Modelo a usar | claude |
| API | temperature | Temperatura de generación | 1.0 |
| APP | window_width | Ancho de ventana | 900 |
| APP | window_height | Alto de ventana | 700 |
| APP | max_history | Máximo entradas historial | 100 |
| SECURITY | validate_ssl | Validar SSL | true |
| SECURITY | rate_limit | Requests por minuto | 10 |

---

## API y Servicios

### Pollinations.ai API

#### Endpoint

```
POST https://gen.pollinations.ai/v1/chat/completions
```

#### Headers

```http
Authorization: Bearer <API_TOKEN>
Content-Type: application/json
User-Agent: PollinationsPromptEnhancer/2.5.0
```

#### Payload

```json
{
  "model": "claude",
  "messages": [
    {
      "role": "system",
      "content": "You are a professional prompt engineer..."
    },
    {
      "role": "user",
      "content": "Your original prompt here"
    }
  ],
  "max_tokens": 1200,
  "temperature": 1.0
}
```

#### Respuesta

```json
{
  "id": "chatcmpl-abc123",
  "object": "chat.completion",
  "created": 1677858248,
  "model": "claude",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Enhanced prompt here..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 150,
    "completion_tokens": 300,
    "total_tokens": 450
  }
}
```

---

## Seguridad

### Medidas Implementadas

| Medida | Descripción |
|--------|-------------|
| **SSL Validation** | Validación de certificados SSL habilitada por defecto |
| **API Token** | Token almacenado en `.env` (no en código) |
| **Rate Limiting** | Máximo 10 requests/minuto |
| **Input Validation** | Validación de longitud de prompt (max 15,000 caracteres) |
| **Atomic Writes** | Escritura atómica para archivos JSON |

### Manejo de Errores

```python
# Errores HTTP manejados
401 Authentication failed - Token inválido
429 Rate Limited - Demasiadas solicitudes
500+ Server Error - Error del servidor

# Errores de red
ConnectionError - Sin conexión
TimeoutError - Timeout de conexión
```

---

## Rendimiento

### Optimizaciones

| Área | Optimización |
|------|-------------|
| **UI Responsiva** | Uso de ThreadPoolExecutor para llamadas API |
| **Logging** | Solo mensajes WARNING a consola |
| **Memoria** | Límite de historial configurable |
| **I/O** | Escrituras atómicas para archivos |

### Requisitos Mínimos

| Recurso | Mínimo | Recomendado |
|---------|--------|-------------|
| RAM | 256 MB | 512 MB |
| CPU | 1 core | 2+ cores |
| Disco | 50 MB | 100 MB |
| Python | 3.10 | 3.11+ |

---

## Diagramas de Clase

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           Diagrama de Clases                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────────┐                                               │
│  │    ConfigManager     │                                               │
│  ├──────────────────────┤                                               │
│  │ + load_config()      │                                               │
│  │ + save_config()      │                                               │
│  │ + get()              │                                               │
│  │ + getint()           │                                               │
│  │ + getboolean()       │                                               │
│  └──────────┬───────────┘                                               │
│             │                                                           │
│             ▼                                                           │
│  ┌──────────────────────┐                                               │
│  │   SecureAPIClient    │◄────────────────────────────┐                 │
│  ├──────────────────────┤                            │                 │
│  │ - base_url           │                            │                 │
│  │ - timeout            │                            │                 │
│  │ - max_retries        │                            │                 │
│  ├──────────────────────┤                            │                 │
│  │ + enhance_prompt()   │                            │                 │
│  │ + _validate_input()  │                            │                 │
│  │ + _rate_limit_check()│                            │                 │
│  │ + _construct_system()│                            │                 │
│  └──────────┬───────────┘                            │                 │
│             │                                        │                 │
│             │ usa                                    │                 │
│             ▼                                        │                 │
│  ┌──────────────────────┐                            │                 │
│  │  PromptEnhancerGUI   │                            │                 │
│  ├──────────────────────┤                            │                 │
│  │ - root               │                            │                 │
│  │ - api_client         │                            │                 │
│  │ - history_manager    │                            │                 │
│  │ - preset_manager     │                            │                 │
│  ├──────────────────────┤                            │                 │
│  │ + create_widgets()   │                            │                 │
│  │ + enhance_prompt()   │                            │                 │
│  │ + show_prompt_history│                            │                 │
│  │ + export_history()   │                            │                 │
│  └──────────────────────┘                            │                 │
│             │                                        │                 │
│             │ coordina                               │                 │
│             ▼                                        │                 │
│  ┌──────────────────────┐ ┌──────────────────────┐  │                 │
│  │   PresetManager      │ │  PromptHistoryManager│  │                 │
│  ├──────────────────────┤ ├──────────────────────┤  │                 │
│  │ + save_preset()      │ │ + add_entry()        │  │                 │
│  │ + get_preset()       │ │ + get_history()      │  │                 │
│  │ + delete_preset()    │ │ + toggle_favorite()  │  │                 │
│  └──────────────────────┘ └──────────────────────┘  │                 │
│             │                                        │                 │
│             │ persistence                             │                 │
│             ▼                                        │                 │
│  ┌──────────────────────────────────────────────────┐│                 │
│  │              JSON Files                          ││                 │
│  │  - config/user_presets.json                      ││                 │
│  │  - logs/prompt_history.json                      ││                 │
│  └──────────────────────────────────────────────────┘│                 │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

<div align="center">

[Inicio](README.md) | [Guía de Usuario](USER_GUIDE.md) | [API Reference](API_REFERENCE.md)

</div>
