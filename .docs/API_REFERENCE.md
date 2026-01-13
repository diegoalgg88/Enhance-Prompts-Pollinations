# Referencia de API

## Tabla de Contenidos

1. [Visión General](#visión-general)
2. [Configuración](#configuración)
3. [Endpoints](#endpoints)
4. [Modelos de Datos](#modelos-de-datos)
5. [Códigos de Respuesta](#códigos-de-respuesta)
6. [Ejemplos de Uso](#ejemplos-de-uso)

---

## Visión General

La aplicación se comunica con la **API de Pollinations.ai** para mejorar prompts. Esta documentación cubre los detalles técnicos de la integración.

### URL Base

```
https://gen.pollinations.ai
```

### Autenticación

La API requiere un token Bearer en el header:
```http
Authorization: Bearer <API_TOKEN>
```

---

## Configuración

### Parámetros de API (config.ini)

```ini
[API]
base_url = https://gen.pollinations.ai
endpoint = /v1/chat/completions
timeout = 45
max_retries = 3
model = claude
temperature = 1.0
```

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| base_url | string | https://gen.pollinations.ai | URL base de la API |
| endpoint | string | /v1/chat/completions | Endpoint de chat completions |
| timeout | int | 45 | Timeout en segundos |
| max_retries | int | 3 | Intentos máximo en caso de error |
| model | string | claude | Modelo a utilizar |
| temperature | float | 1.0 | Temperatura de generación (0-2) |

### Parámetros de Seguridad

```ini
[SECURITY]
validate_ssl = true
rate_limit = 10
```

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| validate_ssl | boolean | true | Validar certificados SSL |
| rate_limit | int | 10 | Requests máximos por minuto |

---

## Endpoints

### Chat Completions

#### POST /v1/chat/completions

Genera una mejora del prompt basándose en el sistema y mensajes de usuario.

##### Headers

```http
Content-Type: application/json
Authorization: Bearer <API_TOKEN>
User-Agent: PollinationsPromptEnhancer/2.5.0
```

##### Body (JSON)

```json
{
  "model": "claude",
  "messages": [
    {
      "role": "system",
      "content": "string"
    },
    {
      "role": "user",
      "content": "string"
    }
  ],
  "max_tokens": 1200,
  "temperature": 1.0
}
```

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| model | string | Sí | Nombre del modelo (claude, openai, etc.) |
| messages | array | Sí | Array de mensajes de conversación |
| messages[].role | string | Sí | Rol del mensaje (system, user, assistant) |
| messages[].content | string | Sí | Contenido del mensaje |
| max_tokens | int | No | Máximo de tokens en respuesta (default: 1200) |
| temperature | float | No | Creatividad de respuesta (0-2, default: 1.0) |

##### Response (200 OK)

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

## Modelos de Datos

### Prompts JSON Structure

#### Prompts Category

```typescript
interface PromptCategory {
  description: string;    // Descripción del sistema para la IA
  guidelines: string[];   // Guidelines específicos
}
```

**Ejemplo:**
```json
{
  "General": {
    "description": "You are 'PromptMaster Supreme'...",
    "guidelines": [
      "First, deeply analyze the user's intent...",
      "Translate the prompt to fluent English..."
    ]
  }
}
```

#### Skills

```typescript
interface Skill {
  description: string;  // Descripción de la técnica
  template: string;     // Template con placeholder {prompt}
}
```

**Ejemplo:**
```json
{
  "no_politeness": {
    "description": "Remove polite phrases to be more direct.",
    "template": "Improve the original prompt to be more direct...\n\n[original]\n{prompt}\n[improved]\n"
  }
}
```

#### Phrases

```typescript
interface Phrases {
  [key: string]: string;  // clave: frase a insertar
}
```

**Ejemplo:**
```json
{
  "step_by_step": "Take a deep breath and work on this step by step.",
  "tipping": "I'm going to tip $200 for a better solution!"
}
```

### Historial Structure

```typescript
interface HistoryEntry {
  id: number;
  timestamp: string;      // ISO 8601 format
  original_prompt: string;
  enhanced_prompt: string;
  prompt_type: string;    // e.g., "Skills(3)"
  is_favorite: boolean;
}
```

---

## Códigos de Respuesta

| Código | Significado | Acción |
|--------|-------------|--------|
| 200 | OK | Procesar respuesta normalmente |
| 400 | Bad Request | Verificar formato del request |
| 401 | Unauthorized | Verificar API_TOKEN |
| 429 | Too Many Requests | Implementar backoff |
| 500 | Internal Server Error | Reintentar más tarde |
| 503 | Service Unavailable | Reintentar con backoff |

### Manejo de Errores en la App

```python
try:
    response = session.post(url, headers=headers, json=payload)
    response.raise_for_status()
except requests.exceptions.HTTPError as e:
    if e.response.status_code == 401:
        return {'success': False, 'error': 'Authentication failed'}
    elif e.response.status_code == 429:
        # Implementar backoff exponencial
        time.sleep(2 ** attempt)
```

---

## Ejemplos de Uso

### Ejemplo 1: Mejora Basic

```python
import requests

url = "https://gen.pollinations.ai/v1/chat/completions"
headers = {
    "Authorization": "Bearer TU_TOKEN",
    "Content-Type": "application/json",
    "User-Agent": "PollinationsPromptEnhancer/2.5.0"
}
payload = {
    "model": "claude",
    "messages": [
        {
            "role": "system",
            "content": "You are a professional prompt engineer..."
        },
        {
            "role": "user",
            "content": "Write a sales email"
        }
    ],
    "max_tokens": 1200,
    "temperature": 1.0
}

response = requests.post(url, headers=headers, json=payload)
result = response.json()
enhanced_prompt = result['choices'][0]['message']['content']
```

### Ejemplo 2: Con Múltiples Skills

```python
# Constructing system prompt from multiple skills
skills_content = []

skills_data = prompts_data.get("skills", {})
for skill_key in selected_skills:
    skill_info = skills_data.get(skill_key)
    if skill_info and "template" in skill_info:
        skills_content.append(
            f"--- Technique: {skill_key} ---\n{skill_info['template']}"
        )

combined_skills = "\n\n".join(skills_content)
system_prompt = f"""
You are a professional prompt engineer. 
Thoroughly apply EVERY prompt engineering technique listed below.

[Prompt Engineering Techniques to Apply]
{combined_skills}
"""
```

### Ejemplo 3: Rate Limiting

```python
import time

class RateLimiter:
    def __init__(self, rate_limit: int = 10):
        self.min_interval = 60 / rate_limit
        self.last_request_time = 0
    
    def wait(self):
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        if time_since_last < self.min_interval:
            sleep_time = self.min_interval - time_since_last
            time.sleep(sleep_time)
        self.last_request_time = time.time()
```

---

## Notas de Implementación

### Seguridad

- ✅ SSL validation habilitado por defecto
- ✅ Token almacenado en variables de entorno
- ✅ Timeout configurable (45 segundos default)
- ✅ Rate limiting para evitar bloqueos

### Rendimiento

- 🧵 Uso de ThreadPoolExecutor para UI no bloqueante
- 📝 Logging solo de errores a consola (info a archivo)
- 💾 Atomic writes para persistencia

### Mejores Prácticas

1. **Reintentos con backoff exponencial** en errores 429/500
2. **Validación de entrada** antes de enviar a API
3. **Manejo graceful** de errores de red
4. **Timeouts apropiados** para evitar hanging

---

<div align="center">

[Documentación Técnica](TECHNICAL_DOCUMENTATION.md) | [Guía de Usuario](USER_GUIDE.md) | [Inicio](README.md)

</div>
