# Guía de Uso: Pollinations.ai Prompt Enhancer

Bienvenido al Mejorador de Prompts con IA. Esta aplicación te ayuda a convertir ideas simples en "prompts" (instrucciones) profesionales y detallados para obtener los mejores resultados de modelos de Inteligencia Artificial como ChatGPT, Claude, Midjourney, etc.

## ¿Qué hace esta aplicación?

Toma tu instrucción original y la reescribe aplicando técnicas avanzadas de "Ingeniería de Prompts". Puedes seleccionar habilidades específicas o frases clave para moldear el resultado final.

---

## Panel de Habilidades (Engineering Skills)

Estas opciones modifican la _estructura_ y el _tono_ de tu prompt.

| Habilidad (Skill)                         | Descripción                                                                   | ¿Cuándo usarla?                                                      |
| :---------------------------------------- | :---------------------------------------------------------------------------- | :------------------------------------------------------------------- |
| **No Politeness** (Sin Cortesía)          | Elimina frases como "por favor" o "¿podrías?". Hace el prompt directo.        | Para tareas robóticas o scripts donde la brevedad es clave.          |
| **Affirmative Sentencing** (Afirmaciones) | Usa lenguaje positivo ("Haz esto") en lugar de negativo ("No hagas aquello"). | Para evitar que la IA se confunda con instrucciones negativas.       |
| **Audience Integration** (Audiencia)      | Define quién leerá la respuesta (ej. "explica para un niño de 5 años").       | Cuando necesitas un tono específico (experto, principiante, niños).  |
| **Role Assignment** (Rol)                 | Asigna un personaje a la IA (ej. "Actúa como un Abogado").                    | Para obtener respuestas con autoridad y terminología específica.     |
| **Penalty Warning** (Advertencia)         | Amenaza con "penalizaciones" si la IA no sigue las reglas.                    | Cuando la IA suele ignorar tus instrucciones estrictas.              |
| **Imperative Task** (Imperativo)          | Inicia con "Tu tarea es..." para dar claridad absoluta.                       | Para tareas complejas donde el objetivo debe estar clarísimo.        |
| **Guideline Indicators** (Indicadores)    | Añade palabras clave y formato específico al final.                           | Cuando requieres un formato de salida estricto (JSON, Lista, etc.).  |
| **Task Decomposition** (Desglose)         | Divide una tarea compleja en pasos numerados.                                 | Para cuentos largos, planes de proyecto o código complejo.           |
| **Fewshot Prompting** (Ejemplos)          | Añade ejemplos de input/output antes de tu petición.                          | La técnica MÁS poderosa para enseñar a la IA un formato nuevo.       |
| **Echo Directive** (Eco)                  | Repite palabras clave para dar énfasis.                                       | (Menos común) Para asegurar que un tema central no se pierda.        |
| **Delimiters** (Delimitadores)            | Usa símbolos como `###` para separar instrucciones de datos.                  | Vital cuando pegas textos largos para resumir o analizar.            |
| **Formatted Prompt** (Formato)            | Estructura el prompt con etiquetas `###Instruction###`, `###Question###`.     | Para mantener el orden en prompts muy largos.                        |
| **Output Primers** (Inicio de Respuesta)  | Termina el prompt guiando la primera palabra de la IA.                        | Para forzar el inicio de una respuesta (ej. terminar con "Código:"). |
| **Cot With Fewshot** (Razonamiento)       | Pide a la IA que "piense paso a paso" antes de responder.                     | Esencial para problemas de matemáticas o lógica.                     |

---

## Panel de Frases (Insert Phrases)

Pequeños "trucos" psicológicos para mejorar la calidad de la IA.

| Frase                   | Efecto                                                                                                     |
| :---------------------- | :--------------------------------------------------------------------------------------------------------- |
| **Step By Step**        | "Piensa paso a paso". Mejora el razonamiento lógico.                                                       |
| **Tipping**             | "Te daré una propina de $200". Motiva a la IA a dar respuestas más largas (es un efecto placebo conocido). |
| **Explain Beginner**    | "Explícame como si fuera un principiante". Simplifica el lenguaje.                                         |
| **Unbiased Response**   | Pide evitar estereotipos y ser neutral.                                                                    |
| **Detailed Writing**    | "Escribe un texto detallado". Evita respuestas cortas y vagas.                                             |
| **Human Like Response** | "Responde de forma natural". Evita el tono robótico.                                                       |
| **Important To Career** | "Es vital para mi carrera". Reduce la pereza de la IA.                                                     |

---

## Cómo Usar la Aplicación

1.  **Escribe tu Prompt**: En el cuadro inferior ("Entrada de Prompt"), escribe tu idea básica.
    - _Ejemplo: "Escribe un email de ventas"._
2.  **Selecciona Habilidades**: En el panel izquierdo, marca las casillas que desees.
    - _Recomendación: "Role Assignment" y "Imperative Task" son un buen inicio._
3.  **Selecciona Frases**: Marca alguna frase extra si lo necesitas.
    - _Recomendación: "Step By Step" casi siempre mejora la calidad._
4.  **Generar**: Haz clic en **Mejorar Prompt** (o presiona Ctrl+Enter).
5.  **Ver Resultado**: El prompt mejorado aparecerá en el chat y se copiará automáticamente al portapapeles si haces clic en "Copiar Resultado".

### Gestión de Presets (Configuraciones)

La aplicación incluye varias configuraciones predefinidas para casos de uso comunes:

- **Default**: Equilibrado para uso general (Asignar Rol + Paso a Paso).
- **Experto en Código**: Optimizado para programación compleja (Razonamiento, Desglose, sin cortesía).
- **Escritor Creativo**: Para narrativa y textos con estilo humano.
- **Datos Estrictos (JSON)**: Para cuando necesitas que la IA devuelva solo datos sin charla.
- **Explicación Sencilla**: Ideal para aprender temas nuevos o explicárselos a otros.
- **Analítico y Lógico**: Para resolución de problemas matemáticos o de lógica.
- **Tarea Urgente**: Instrucciones directas y estrictas para resultados rápidos.

Puedes cargar estos desde el menú desplegable "Presets", o **guardar los tuyos propios** usando el botón "Guardar".

### Menú Superior

- **Archivo > Exportar Conversación**: Guarda todo el historial en un archivo de texto.
- **Archivo > Ver Historial**: Abre una ventana para ver, buscar y gestionar tus prompts anteriores.

---

_Desarrollado para DG Development_
