# Guía de Solución de Problemas

## Tabla de Contenidos

1. [Problemas de Instalación](#problemas-de-instalación)
2. [Problemas de Ejecución](#problemas-de-ejecución)
3. [Problemas de API](#problemas-de-api)
4. [Problemas de Interfaz](#problemas-de-interfaz)
5. [Problemas de Rendimiento](#problemas-de-rendimiento)
6. [Recopilar Información para Reporte](#recopilar-información-para-reporte)

---

## Problemas de Instalación

### Python no Encontrado

**Error:**
```
'python' is not recognized as an internal or external command
```

**Causa:** Python no está en las variables de entorno del sistema.

**Solución:**
```cmd
:: Verificar si Python está instalado
where python

:: Si no está, añadir al PATH temporalmente
set PATH=C:\Python311;%PATH%

:: O usar el ejecutable directo
C:\Python311\python.exe main.py
```

---

### Error al Crear Entorno Virtual

**Error:**
```
Error creating virtual environment: [Errno 13] Permission denied
```

**Causa:** No hay permisos suficientes para crear archivos.

**Solución:**
```cmd
:: Ejecutar como administrador
run.bat

:: O crear entorno manualmente
python -m venv .venv
```

---

### Error de Dependencias

**Error:**
```
ERROR: Could not find a version that satisfies the requirement requests
```

**Causa:** Problemas con pip o conexión a internet.

**Solución:**
```cmd
:: Actualizar pip
python -m pip install --upgrade pip

:: Limpiar caché de pip
pip cache purge

:: Instalar manualmente
pip install requests python-dotenv
```

---

## Problemas de Ejecución

### Archivo .env No Encontrado

**Error:**
```
Archivo '.env' no encontrado.
Por favor crea un archivo '.env' con tu token.
```

**Solución:**
1. Crear archivo `.env` en la raíz del proyecto
2. Añadir: `API_TOKEN=tu-token-aqui`
3. Verificar que no tiene extensión `.env.txt`

```cmd
:: Verificar contenido
type .env
```

---

### Token No Configurado

**Error:**
```
API_TOKEN no encontrado o no configurado en el archivo .env.
```

**Solución:**
1. Verificar el formato del `.env`:
```env
API_TOKEN=sk-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```
2. Sin espacios alrededor del `=`
3. Sin comillas

---

### Error al Iniciar aplicación

**Error:**
```
A critical error occurred: [error message]
```

**Solución:**
1. Verificar `output.log` creado por `run.bat`
2. Revisar logs en `logs/PromptEnhancer_*.log`
3. Verificar `config.ini` tiene formato correcto

---

## Problemas de API

### Error 401 - Token Inválido

**Error:**
```
Authentication failed. Check your API_TOKEN.
```

**Causas posibles:**
- Token expirado
- Token incorrecto
- Token revokeado

**Solución:**
1. Visitar [pollinations.ai](https://pollinations.ai/)
2. Iniciar sesión
3. Regenerar token
4. Actualizar `.env`

---

### Error 429 - Rate Limit

**Error:**
```
Too Many Requests. Please wait before making another request.
```

**Causa:** Demasiadas solicitudes en poco tiempo.

**Solución:**
- La aplicación implementa backoff automático
- Esperar 1-2 minutos
- Reducir frecuencia de uso

---

### Error de Conexión

**Error:**
```
Connection failed: [error message]
```

**Solución:**
```cmd
:: Verificar conexión a internet
ping google.com

:: Verificar disponibilidad de API
curl https://gen.pollinations.ai

:: Verificar SSL
python -c "import ssl; print('SSL OK' if ssl.create_default_context() else 'SSL FAIL')"
```

---

### Timeout

**Error:**
```
HTTPSConnectionPool(...): Read timed out
```

**Solución:**
1. Aumentar timeout en `config.ini`:
```ini
[API]
timeout = 60
```
2. Verificar velocidad de internet
3. Verificar que la API está disponible

---

## Problemas de Interfaz

### GUI No Responde

**Síntoma:** La interfaz se congela.

**Causa:** La aplicación está esperando respuesta de API.

**Solución:**
1. ✅ La aplicación usa threading - la UI debería mantenerse responsiva
2. Verificar spinner en barra de estado
3. Revisar conexión a internet

---

### Elementos de UI No Visibles

**Síntoma:** Paneles vacíos o distorsionados.

**Solución:**
1. Maximizar ventana manualmente
2. Reiniciar aplicación
3. Verificar resolución de pantalla

---

### Error al Copiar

**Síntoma:** El botón "Copiar Resultado" está deshabilitado.

**Solución:**
1. Primero debe completarse una mejora de prompt
2. Verificar que hay un resultado en el historial

---

### Historial No se Guarda

**Síntoma:** El historial se pierde al cerrar.

**Solución:**
```cmd
:: Verificar permisos de escritura en logs/
icacls logs/ /grant everyone:W

:: Verificar que prompt_history.json se crea
dir logs\
```

---

## Problemas de Rendimiento

### Uso Elevado de Memoria

**Solución:**
```ini
# En config.ini
[APP]
max_history = 50  # Reducir de 100
```

---

### Inicio Lento

**Solución:**
1. Verificar que el entorno virtual está activo
2. Deshabilitar antivirus temporalmente para prueba
3. Verificar disco con espacio suficiente

---

## Recopilar Información para Reporte

### Información del Sistema

Ejecutar este comando y guardar la salida:

```cmd
:: Versión de Python
python --version

:: Versión de pip
pip --version

:: Sistema operativo
systeminfo | findstr /C:"OS Name" /C:"OS Version"

:: Contenido de config.ini
type config.ini

:: Últimas líneas del log
tail -20 logs\PromptEnhancer_*.log
```

### Crear Reporte de Bug

Cuando abras un issue, incluye:

```markdown
## Descripción
[Describe el problema claramente]

## Pasos para Reproducir
1. [Primer paso]
2. [Segundo paso]
3. [Tercer paso]

## Comportamiento Esperado
[Qué debería pasar]

## Comportamiento Actual
[Qué realmente pasa]

## Capturas de Pantalla
[Añade capturas si es posible]

## Entorno
- OS: [ej. Windows 11]
- Python: [ej. 3.11.5]
- Versión App: [ej. 2.5.0]

## Logs Relevantes
```
[pega aquí los logs relevantes]
```

## Soluciones Intentadas
1. [Primera solución intentada]
2. [Segunda solución intentada]
```

---

## Comandos de Diagnóstico

### Verificar Instalación

```cmd
:: 1. Verificar Python
python --version

:: 2. Verificar pip
pip --version

:: 3. Verificar dependencias
pip list | findstr requests
pip list | findstr python-dotenv

:: 4. Verificar archivos necesarios
dir *.py
dir config/
dir utils/
```

### Verificar API

```cmd
:: Test básico de conectividad
curl -X POST https://gen.pollinations.ai/v1/chat/completions ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer TU_TOKEN" ^
  -d "{\"model\": \"claude\", \"messages\": [{\"role\": \"user\", \"content\": \"test\"}]}"
```

---

## Contactar Soporte

Si none de las soluciones funciona:

1. **GitHub Issues**: [Crear nuevo issue](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations/issues/new)
2. **Email**: diegoalgg88@gmail.com

Incluye siempre:
- Descripción del problema
- Pasos para reproducir
- Mensajes de error exactos
- Logs relevantes

---

<div align="center">

[Guía de Instalación](INSTALLATION_GUIDE.md) | [Documentación Técnica](TECHNICAL_DOCUMENTATION.md) | [GitHub Issues](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations/issues)

</div>
