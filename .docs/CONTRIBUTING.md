# Guía de Contribuciones

¡Gracias por tu interés en contribuir a Pollinations.ai Prompt Enhancer! Esta guía te ayudará a entender cómo puedes participar en el desarrollo del proyecto.

---

## Tabla de Contenidos

1. [Código de Conducta](#código-de-conducta)
2. [Cómo Contribuir](#cómo-contribuir)
3. [Proceso de Desarrollo](#proceso-de-desarrollo)
4. [Estándares de Código](#estándares-de-código)
5. [Envío de Pull Requests](#envío-de-pull-requests)
6. [Reporte de Bugs](#reporte-de-bugs)
7. [Solicitud de Nuevas Funcionalidades](#solicitud-de-nuevas-funcionalidades)

---

## Código de Conducta

Este proyecto sigue nuestro [Código de Conducta](CODE_OF_CONDUCT.md). Al participar en este proyecto, te comprometes a respetar este código.

---

## Cómo Contribuir

### Formas de Contribuir

Hay muchas formas de contribuir al proyecto:

| Tipo de Contribución | Descripción |
|---------------------|-------------|
| 🐛 **Reporte de Bugs** | Encontrar y reportar errores |
| 💡 **Mejoras** | Proponer nuevas funcionalidades |
| 📝 **Documentación** | Mejorar o crear documentación |
| 🔧 **Código** | Enviar pull requests con correcciones o mejoras |
| 🎨 **UI/UX** | Proponer mejoras de interfaz |
| 🌍 **Traducciones** | Traducir la aplicación a otros idiomas |

### Primeros Pasos

1. **Fork el repositorio**
2. **Clona tu fork localmente:**
   ```bash
   git clone https://github.com/diegoalgg88/Enhance-Prompts-Pollinations.git
   cd Enhance-Prompts-Pollinations
   ```

3. **Crea una rama para tu funcionalidad:**
   ```bash
   git checkout -b feature/nueva-funcionalidad
   ```

4. **Instala las dependencias:**
   ```bash
   python setup.py
   ```

5. **Haz tus cambios y pruébalos**

---

## Proceso de Desarrollo

### Flujo de Trabajo Git

```
┌─────────────────────────────────────────────────────────────┐
│                    Flujo de Contribución                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. Fork    ────────►  2. Clone    ────────►  3. Branch    │
│                      │                          │           │
│                      ▼                          ▼           │
│              [Tu Repositorio]          [Nueva Rama]         │
│                                                     │       │
│                      8. Merge ◄────────── 7. PR    │       │
│                              │           Review   │       │
│                              ▼                       │       │
│                      [Rama Principal]                │       │
│                                                     │       │
│  4. Cambios  ────────►  5. Commit  ────────►  6. Push     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Ramas

| Tipo de Rama | Prefijo | Ejemplo |
|--------------|---------|---------|
| Funcionalidad | `feature/` | `feature/nueva-funcionalidad` |
| Bugfix | `bugfix/` | `bugfix/correccion-error` |
| Hotfix | `hotfix/` | `hotfix/urgente-correccion` |
| Documentación | `docs/` | `docs/mejora-readme` |
| Experimento | `experiment/` | `experiment/nueva-ui` |

---

## Estándares de Código

### Estilo de Código Python

Seguimos las convenciones PEP 8 con algunas modificaciones:

```python
# ✓ Correcto
def mi_funcion(parametro1: str, parametro2: int) -> bool:
    """Descripción breve de la función.
    
    Args:
        parametro1: Descripción del primer parámetro
        parametro2: Descripción del segundo parámetro
    
    Returns:
        Descripción del valor de retorno
    """
    if parametro2 > 0:
        return True
    return False

# ✗ Incorrecto
def mifuncion(p1,p2):
    if p2>0:return True
    return False
```

### Reglas de Nomenclatura

| Tipo | Convención | Ejemplo |
|------|------------|---------|
| Clases | PascalCase | `PromptEnhancerGUI` |
| Funciones | snake_case | `enhance_prompt()` |
| Variables | snake_case | `api_token` |
| Constantes | UPPER_SNAKE_CASE | `MAX_RETRIES` |
| Módulos | snake_case | `api_client` |

### Documentación de Código

Todas las funciones deben tener docstrings:

```python
def enhance_prompt(self, prompt: str, skills: list[str]) -> dict:
    """Mejora un prompt aplicando las habilidades seleccionadas.
    
    La función envía el prompt original junto con las técnicas de
    ingeniería de prompts seleccionadas a la API de Pollinations.ai
    para su mejora.
    
    Args:
        prompt: El texto original del prompt a mejorar
        skills: Lista de claves de habilidades a aplicar
    
    Returns:
        Dictionary con las claves 'success', 'enhanced_prompt' y 'error'
    
    Raises:
        ValueError: Si el prompt está vacío o es None
    """
    pass
```

### Type Hints

El uso de type hints es obligatorio:

```python
# ✓ Correcto
def process_data(data: dict[str, Any], count: int = 10) -> list[str]:
    ...

# ✗ Incorrecto
def process_data(data, count=10):
    ...
```

---

## Envío de Pull Requests

### Antes de Enviar

1. ✅ Asegúrate de que el código pasa todas las pruebas
2. ✅ Ejecuta el linter y formateador de código
3. ✅ Actualiza la documentación si es necesario
4. ✅ Añade tests para nuevas funcionalidades
5. ✅ Verifica que tus cambios no rompan funcionalidades existentes

### Crear un Pull Request

1. **Ve a GitHub** y haz clic en "New Pull Request"
2. **Selecciona tu rama** como "compare" y la rama principal como "base"
3. **Completa el template** de PR:

```markdown
## Descripción
[Describe brevemente tus cambios]

## Tipo de Cambio
- [ ] Bugfix (corrección de error)
- [ ] Nueva funcionalidad
- [ ] Cambio breaking
- [ ] Documentación

## Cómo Se Ha Probado?
[Describe cómo probaste tus cambios]

## Checklist
- [ ] Mi código sigue el estilo de código del proyecto
- [ ] He realizado una auto-revisión de mi código
- [ ] He documentado mis cambios
- [ ] He actualizado las pruebas correspondientes
```

### Proceso de Revisión

```
┌─────────────────────────────────────────────────────────┐
│              Proceso de Revisión de PR                  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. Submission    ─────►   2. Review Inicial           │
│                                    │                    │
│                                    ▼                    │
│                            [¿Cambios requeridos?]       │
│                               │         │              │
│                      Sí ◄─────┴─────►  No              │
│                       │                    │           │
│                       ▼                    ▼           │
│              3. Realizar          4. Aprobación        │
│                 Cambios                         │       │
│                                               ▼       │
│                                         5. Merge       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Reporte de Bugs

### Formato de Reporte de Bug

Cuando reportas un bug, por favor incluye:

```markdown
## Descripción del Bug
[Descripción clara y concisa del problema]

## Pasos para Reproducir
1. Ve a '...'
2. Haz clic en '....'
3. Desplázate hasta '....'
4. Observa el error

## Comportamiento Esperado
[Qué debería pasar]

## Comportamiento Actual
[Qué realmente pasa]

## Capturas de Pantalla
[Si aplica, añade capturas de pantalla]

## Entorno
- OS: [ej. Windows 11]
- Python: [ej. 3.11.5]
- Versión de App: [ej. 2.5.0]

## Logs Relevantes
[Añade logs relevantes aquí]
```

---

## Solicitud de Nuevas Funcionalidades

### Formato de Feature Request

```markdown
## Resumen
[Título corto y descriptivo]

## Problema Resuelto
[Describe el problema que esta funcionalidad resolvería]

## Solución Propuesta
[Describe tu solución propuesta]

## Alternativas Consideradas
[Describe soluciones alternativas que consideraste]

## Información Adicional
[Añade cualquier información adicional]
```

---

## Comunidad

- **GitHub Issues**: Para reportes de bugs y solicitudes de features
- **GitHub Discussions**: Para preguntas y discusiones generales
- **Email**: Para asuntos privados: diegoalgg88@gmail.com

---

<div align="center">

¡Gracias por contribuir a Pollinations.ai Prompt Enhancer! ❤️

</div>
