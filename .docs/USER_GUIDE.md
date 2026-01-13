# Guía de Usuario

## Tabla de Contenidos

1. [Introducción](#introducción)
2. [Instalación](#instalación)
3. [Interfaz de Usuario](#interfaz-de-usuario)
4. [Uso Básico](#uso-básico)
5. [Habilidades de Ingeniería de Prompts](#habilidades-de-ingeniería-de-prompts)
6. [Frases de Mejora](#frases-de-mejora)
7. [Sistema de Presets](#sistema-de-presets)
8. [Historial y Gestión](#historial-y-gestión)
9. [Exportación](#exportación)
10. [Atajos de Teclado](#atajos-de-teclado)

---

## Introducción

### ¿Qué es Pollinations.ai Prompt Enhancer?

Es una herramienta de escritorio que te ayuda a crear **prompts profesionales** y efectivos para modelos de IA como ChatGPT, Claude, Midjourney, etc.

### ¿Cómo funciona?

1. **Escribes** tu idea o instrucción básica
2. **Seleccionas** técnicas de ingeniería de prompts (habilidades)
3. **Aplicas** frases que mejoran el rendimiento de la IA
4. **La app** envía todo a la API de Pollinations.ai
5. **Recibes** un prompt mejorado y optimizado

---

## Instalación

### Requisitos Previos

| Requisito | Versión Mínima |
|-----------|----------------|
| Sistema Operativo | Windows 10/11 |
| Python | 3.10 o superior |
| Memoria RAM | 256 MB |
| Espacio en Disco | 50 MB |

### Pasos de Instalación

1. **Descarga el proyecto** desde GitHub:
   ```bash
   git clone https://github.com/diegoalgg88/Enhance-Prompts-Pollinations.git
   cd Enhance-Prompts-Pollinations
   ```

2. **Crea tu archivo `.env`** con tu token de API:
   ```env
   API_TOKEN=tu-token-de-pollinations-ai-aqui
   ```

3. **Ejecuta el setup:**
   ```bash
   python setup.py
   ```

4. **Inicia la aplicación:**
   - Doble clic en `run.bat`
   - O ejecuta: `run.bat`

> ⚠️ **Nota:** El script `run.bat` solicitará permisos de administrador.

---

## Interfaz de Usuario

### Layout Principal

```
┌─────────────────────────────────────────────────────────────────────┐
│ 🖥️ Pollinations.ai Prompt Enhancer v2.5.0              [_][□][X]   │
├─────────────────────────────────────────────────────────────────────┤
│ ┌─────────────────────────┐ ┌─────────────────────────────────────┐ │
│ │ 📦 PRESETS              │ │ 💬 HISTORIAL DE CONVERSACIÓN        │ │
│ │                         │ │                                     │ │
│ │ [▼ Default        ]     │ │ [14:30:15] >>> Mejorado:            │ │
│ │ [🔄 Cargar] [💾 Guardar]│ │ "Actúa como un experto vendedor..." │ │
│ │ [🗑️ Borrar  ]           │ │                                     │ │
│ ├─────────────────────────┤ │ [14:30:10] Original:                │ │
│ │ ⚡ HABILIDADES          │ │ "Escribe un email de ventas"        │ │
│ │ [☑️ Todos] [⬜ Ninguno]  │ │                                     │ │
│ │                         │ └─────────────────────────────────────┘ │
│ │ ☑ Sin Cortesía          │ ┌─────────────────────────────────────┐ │
│ │ ☑ Sentencias Afirmativas│ │ 📝 ENTRADA DE PROMPT                 │ │
│ │ ☑ Integrar Audiencia    │ │                                      │ │
│ │ ☑ Asignar Rol           │ │ [Escribe aquí tu prompt original...] │ │
│ │ ☐ Advertencia Penalización│ │                                      │ │
│ │ ☐ Tarea Imperativa      │ │    [✨ MEJORAR PROMPT] [📋 COPIAR]  │
│ │ ☐ Indicadores Guía      │ └─────────────────────────────────────┘ │
│ │ ☐ Desglose Tarea        │ ┌─────────────────────────────────────┐ │
│ │ ☐ Ejemplos (Few-Shot)   │ │ 📊 Estado: Listo                     │ │
│ │ ☐ Delimitadores         │ └─────────────────────────────────────┘ │
│ │ ☐ Formateado            │                                         │
│ ├─────────────────────────┤                                         │
│ │ 📝 FRASES               │                                         │
│ │ [☑️ Todos] [⬜ Ninguno]  │                                         │
│ │ ☐ Paso a Paso           │                                         │
│ │ ☐ Propina ($200)        │                                         │
│ │ ☐ Explicar Principiante │                                         │
│ │ ☐ Respuesta Detallada   │                                         │
│ │ ☐ Respuesta Natural     │                                         │
│ │ ☐ Importante Carrera    │                                         │
│ └─────────────────────────┘                                         │
├─────────────────────────────────────────────────────────────────────┤
│ 🗄️ Archivo   │   📖 Ayuda                                            │
├─────────────────────────────────────────────────────────────────────┤
```

### Descripción de Paneles

| Panel | Descripción |
|-------|-------------|
| **Presets** | Configuraciones predefinidas rápidas |
| **Habilidades** | Técnicas de ingeniería de prompts |
| **Frases** | Frases que mejoran el rendimiento IA |
| **Historial** | Conversación actual |
| **Entrada** | Prompt original a mejorar |
| **Estado** | Indicador de actividad |

---

## Uso Básico

### Paso a Paso

#### 1. Escribe tu Prompt Original

En el área de texto inferior, escribe tu idea básica:

```
Ejemplo: "Escribe un email de ventas para un producto de moda"
```

#### 2. Selecciona Habilidades

En el panel izquierdo, marca las casillas de las técnicas que deseas aplicar:

| Habilidad | Efecto |
|-----------|--------|
| Asignar Rol | La IA actuará como experto |
| Tarea Imperativa | Objetivos claros |
| Audiencia | Tono apropiado para el lector |

#### 3. (Opcional) Añade Frases

Selecciona frases adicionales si deseas mejorar la calidad:

- **Paso a Paso**: Para razonamiento lógico
- **Propina $200**: Respuestas más detalladas
- **Explicar Principiante**: Lenguaje simple

#### 4. Mejora el Prompt

Haz clic en **"✨ Mejorar Prompt"** o presiona `Ctrl + Enter`

#### 5. Copia el Resultado

El prompt mejorado aparece en el historial. Haz clic en **"📋 Copiar Resultado"** para copiarlo.

---

## Habilidades de Ingeniería de Prompts

### Descripción Completa

| Habilidad (Español) | Habilidad (English) | Descripción | Cuándo Usarla |
|---------------------|---------------------|-------------|---------------|
| **Sin Cortesía** | No Politeness | Elimina "por favor", "¿podrías?" | Scripts, tareas robóticas |
| **Sentencias Afirmativas** | Affirmative Sentencing | Usa "haz esto" en lugar de "no hagas" | Evitar confusiones |
| **Integrar Audiencia** | Audience Integration | Define quién leerá la respuesta | Explicaciones, tutoriales |
| **Asignar Rol** | Role Assignment | La IA actúa como experto | Respuestas autorizadas |
| **Advertencia Penalización** | Penalty Warning | "Serás penalizado si no..." | Cuando la IA ignora reglas |
| **Tarea Imperativa** | Imperative Task | "Tu tarea es..." | Objetivos claros |
| **Indicadores Guía** | Guideline Indicators | Añade palabras clave y formato | Formatos específicos (JSON) |
| **Desglose Tarea** | Task Decomposition | Pasos numerados | Tareas complejas |
| **Ejemplos (Few-Shot)** | Few-Shot Prompting | Añade ejemplos de input/output | Enseñar formato |
| **Directiva Eco** | Echo Directive | Repite palabras clave | Énfasis en tema |
| **Delimitadores** | Delimiters | Usa `###` para separar | Textos largos |
| **Prompt Formateado** | Formatted Prompt | Estructura con etiquetas | Organización |
| **Iniciadores Salida** | Output Primers | Inicia la respuesta | Formato específico |
| **Razonamiento + Ejemplos** | CoT with Few-Shot | Piensa paso a paso | Matemáticas, lógica |

### Ejemplos Prácticos

#### Original → Mejorado

**Original:**
```
Por favor, ¿podrías explicarme cómo funciona la fotosíntesis?
```

**Con "Sin Cortesía" + "Asignar Rol":**
```
Actúa como un profesor de biología. Explica cómo funciona la fotosíntesis.
```

**Con "Audiencia" + "Indicadores Guía":**
```
Explica la fotosíntesis para un estudiante de secundaria.
Keywords: luz, clorofila, oxígeno, glucosa.
Formato: Párrafo de 200 palabras con definiciones claras.
```

---

## Frases de Mejora

### Efectos Psicológicos

| Frase | Efecto | Investigación |
|-------|--------|---------------|
| **Paso a Paso** | Mejora el razonamiento lógico | Chain-of-Thought prompting |
| **Propina $200** | Respuestas más detalladas | Efecto placebo conocido |
| **Explicar Principiante** | Simplifica el lenguaje | Teoría de la carga cognitiva |
| **Respuesta Imparcial** | Evita estereotipos | Sesgo algorítmico |
| **Escritura Detallada** | Evita respuestas cortas | Prompt engineering |
| **Respuesta Natural** | Tono humano | Human-in-the-loop |
| **Importante Carrera** | Reduce "pereza" IA | Incentivos psicológicos |

### Combinaciones Recomendadas

| Objetivo | Habilidades | Frases |
|----------|-------------|--------|
| Código técnico | Sin Cortesía, Desglose | Paso a Paso |
| Explicación educativa | Audiencia, Formateado | Explicar Principiante |
| Email ventas | Rol, Imperativo | Propina $200 |
| Análisis lógico | Razonamiento + Ejemplos | Paso a Paso |
| Creativo | Rol, Few-Shot | Respuesta Natural |

---

## Sistema de Presets

### Presets Incluidos

| Preset | Habilidades | Frases | Uso |
|--------|-------------|--------|-----|
| **Default** | Rol, Tarea Imperativa | Paso a Paso | Uso general |
| **Experto Código** | Sin Cortesía, Desglose, Razonamiento | Paso a Paso | Programación |
| **Escritor Creativo** | Few-Shot, Rol, Delimitadores | Respuesta Natural | Narrativa |
| **Datos JSON** | Indicadores, Formateado | - | Estructura estricta |
| **Explicación** | Audiencia, Formateado | Explicar Principiante | Educación |
| **Analítico** | Razonamiento, Few-Shot | Paso a Paso | Matemáticas/Lógica |
| **Tarea Urgente** | Imperativo, Sin Cortesía | - | Resultados rápidos |

### Gestionar Presets

#### Guardar Preset Actual

1. Configura tus habilidades y frases favoritas
2. Haz clic en **"💾 Guardar"**
3. Ingresa un nombre
4. El preset se guardará y cargará automáticamente al inicio

#### Cargar Preset

1. Selecciona el preset del dropdown
2. Se aplicarán automáticamente las habilidades y frases

#### Eliminar Preset

1. Selecciona el preset
2. Haz clic en **"🗑️ Borrar"**

---

## Historial y Gestión

### Ver Historial Completo

1. Ve a **Archivo > Ver Historial de Prompts**
2. Se abrirá una ventana con todos los prompts guardados

### Funciones del Historial

| Botón | Acción |
|-------|--------|
| **Filtrar** | Ver todos o solo favoritos |
| **Alternar Favorito** | Marcar como favorito |
| **Ver Detalles** | Ver prompt original y mejorado |
| **Copiar Mejorado** | Copiar al portapapeles |
| **Borrar** | Eliminar entrada |
| **Borrar Todo** | Limpiar historial |

### Marcar Favoritos

Los prompts marcados con ⭐ se pueden filtrar fácilmente.

---

## Exportación

### Exportar Conversación

1. Ve a **Archivo > Exportar Conversación**
2. Elige formato:
   - **Archivos de Texto** (.txt)
   - **Archivos Markdown** (.md)
3. Selecciona ubicación y nombre de archivo
4. Haz clic en **Guardar**

### Contenido Exportado

```
[14:30:15] >>> Mejorado:
Actúa como un experto vendedor de moda...

[14:30:10] Original:
Escribe un email de ventas para ropa
```

---

## Atajos de Teclado

| Atajo | Acción |
|-------|--------|
| `Ctrl + Enter` | Mejorar prompt |
| `Ctrl + C` | Copiar selección del historial |
| `Click Derecho` | Menú contextual en historial |

---

## Solución de Problemas

### Problemas Comunes

| Problema | Solución |
|----------|----------|
| No carga la GUI | Verificar Python instalado |
| Error de token | Verificar `.env` con API_TOKEN correcto |
| Sin respuesta API | Verificar conexión a internet |
| GUI congelada | Esperar, las llamadas son asíncronas |
| Error SSL | Verificar `validate_ssl = true` en config.ini |

### Mensajes de Error

| Error | Significado | Solución |
|-------|-------------|----------|
| "API_TOKEN no encontrado" | Falta token en .env | Añadir token válido |
| "Error de conexión" | Sin internet | Verificar conexión |
| "HTTP 401" | Token inválido | Regenerar token |
| "HTTP 429" | Rate limit | Esperar 1 minuto |

---

<div align="center">

¿Necesitas más ayuda? Revisa la [documentación técnica](TECHNICAL_DOCUMENTATION.md) o [abre un issue](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations/issues)

</div>
