# Guía de Instalación

## Tabla de Contenidos

1. [Requisitos del Sistema](#requisitos-del-sistema)
2. [Pre-Instalación](#pre-instalación)
3. [Método 1: Instalación Estándar](#método-1-instalación-estándar)
4. [Método 2: Instalación Manual](#método-2-instalación-manual)
5. [Configuración del Token API](#configuración-del-token-api)
6. [Verificación de Instalación](#verificación-de-instalación)
7. [Desinstalación](#desinstalación)
8. [Solución de Problemas](#solución-de-problemas)

---

## Requisitos del Sistema

### Requisitos Mínimos

| Componente | Requisito |
|------------|-----------|
| **Sistema Operativo** | Windows 10 / Windows 11 |
| **Arquitectura** | x64 (64-bit) |
| **Python** | 3.10 o superior |
| **RAM** | 256 MB disponibles |
| **Espacio en Disco** | 50 MB libres |
| **Conexión a Internet** | Requerida para API |

### Requisitos Recomendados

| Componente | Recomendado |
|------------|-------------|
| **Sistema Operativo** | Windows 11 |
| **Python** | 3.11 o superior |
| **RAM** | 512 MB |
| **Espacio en Disco** | 100 MB |
| **Conexión** | Banda ancha estable |

### Dependencias Python

Las siguientes librerías se instalarán automáticamente:

```
requests>=2.31.0
python-dotenv>=1.0.0
```

---

## Pre-Instalación

### Paso 1: Verificar Python Instalado

Abre una terminal (CMD o PowerShell) y verifica:

```cmd
python --version
```

Deberías ver algo como:
```
Python 3.11.5
```

### Paso 2: Verificar pip

```cmd
pip --version
```

Deberías ver:
```
pip 23.3.1 from C:\Python311\Lib\site-packages\pip (python 3.11)
```

### Paso 3: Si no tienes Python

1. Descarga Python desde [python.org](https://www.python.org/downloads/)
2. Ejecuta el instalador
3. ⚠️ **Importante**: Marca "Add Python to PATH"
4. Haz clic en "Install Now"

---

## Método 1: Instalación Estándar

### Paso 1: Descargar el Proyecto

**Opción A: Git (recomendado)**
```cmd
git clone https://github.com/diegoalgg88/Enhance-Prompts-Pollinations.git
cd Enhance-Prompts-Pollinations
```

**Opción B: Descargar ZIP**
1. Ve a [GitHub Repository](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations)
2. Haz clic en "Code" > "Download ZIP"
3. Extrae el archivo en tu ubicación deseada

### Paso 2: Configurar el Token API

Crea un archivo `.env` en la raíz del proyecto:

```env
API_TOKEN=tu-token-de-pollinations-ai-aqui
```

> 📝 **Nota**: Para obtener tu token, visita [pollinations.ai](https://pollinations.ai/)

### Paso 3: Ejecutar el Setup

```cmd
python setup.py
```

Este script:
- ✅ Creará un entorno virtual en `.venv/`
- ✅ Instalará las dependencias necesarias
- ✅ Verificará la instalación

### Paso 4: Iniciar la Aplicación

```cmd
run.bat
```

> ⚠️ **Nota**: El script solicitará permisos de administrador.

---

## Método 2: Instalación Manual

### Paso 1: Crear Entorno Virtual

```cmd
python -m venv .venv
```

### Paso 2: Activar el Entorno Virtual

```cmd
.venv\Scripts\activate
```

Verás `(.venv)` al inicio de tu línea de comandos.

### Paso 3: Instalar Dependencias

```cmd
pip install -r requirements.txt
```

### Paso 4: Configurar Token API

Crea el archivo `.env`:
```env
API_TOKEN=tu-token-aqui
```

### Paso 5: Ejecutar la Aplicación

```cmd
python main.py
```

---

## Configuración del Token API

### ¿Dónde obtener el token?

1. Ve a [pollinations.ai](https://pollinations.ai/)
2. Inicia sesión o crea una cuenta
3. Busca la sección de API o API Token
4. Genera o copia tu token

### Archivo .env

Crea un archivo llamado `.env` en la raíz del proyecto:

```
# Enhance-Prompts-Pollinations/.env
API_TOKEN=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### Seguridad del Token

⚠️ **Importante**:
- ✅ Nunca compartas tu token
- ✅ No subas `.env` a GitHub
- ✅ El `.gitignore` ya incluye `.env`

---

## Verificación de Instalación

### Checklist de Verificación

- [ ] Python 3.10+ instalado
- [ ] Proyecto descargado correctamente
- [ ] Archivo `.env` creado con token válido
- [ ] Entorno virtual creado
- [ ] Dependencias instaladas
- [ ] Aplicación inicia sin errores

### Prueba Rápida

1. Ejecuta la aplicación con `run.bat`
2. Escribe un prompt simple: "Escribe un email"
3. Selecciona "Default" preset
4. Haz clic en "Mejorar Prompt"
5. Verifica que aparezca el resultado

### Verificar Logs

Revisa los archivos en `logs/`:
```
logs/
├── PromptEnhancer_20240115.log
└── prompt_history.json
```

---

## Desinstalación

### Para eliminar completamente:

1. **Cierra la aplicación** si está abierta
2. **Elimina la carpeta** del proyecto
3. **Elimina el entorno virtual** (si instalaste globalmente):
   ```cmd
   pip uninstall requests python-dotenv
   ```
4. **Opcional**: Elimina los archivos de logs en `logs/`

---

## Solución de Problemas

### Error: "python no se reconoce"

```
'python' is not recognized as an internal or external command
```

**Solución**:
1. Reinstalar Python marcando "Add Python to PATH"
2. O añadir Python manualmente al PATH:
   ```
   setx PATH "%PATH%;C:\Python311" /M
   ```

### Error: "No module named 'dotenv'"

```
ModuleNotFoundError: No module named 'dotenv'
```

**Solución**:
```cmd
.venv\Scripts\activate
pip install python-dotenv
```

### Error: "API_TOKEN no encontrado"

```
Error: API_TOKEN not configured in .env file
```

**Solución**:
1. Verificar que el archivo `.env` existe en la raíz
2. Verificar el formato: `API_TOKEN=tu-token`
3. Sin espacios alrededor del `=`

### Error: "SSL Certificate Verify Failed"

```
SSLError: SSL certificate verification failed
```

**Solución**:
1. Verificar conexión a internet
2. Actualizar certificados:
   ```cmd
   pip install --upgrade certifi
   ```
3. O deshabilitar temporalmente (no recomendado):
   ```ini
   # en config.ini
   validate_ssl = false
   ```

### Error: "HTTP 401 - Authentication Failed"

```
Authentication failed. Check your API_TOKEN.
```

**Solución**:
1. Verificar que el token es correcto
2. Regenerar token en Pollinations.ai
3. Actualizar `.env` con el nuevo token

### Error: "HTTP 429 - Too Many Requests"

```
Rate limit exceeded. Please wait before making another request.
```

**Solución**:
1. La aplicación implementa rate limiting automático
2. Esperar 1-2 minutos
3. Reducir requests si el problema persiste

### Error: "Connection Timeout"

```
Connection failed: HTTPSConnectionPool(...): Read timed out
```

**Solución**:
1. Verificar conexión a internet
2. Aumentar timeout en `config.ini`:
   ```ini
   timeout = 60
   ```
3. Verificar que la API de Pollinations.ai está disponible

### Error: "Virtual environment creation failed"

```
Error creating virtual environment: [Errno 13] Permission denied
```

**Solución**:
1. Ejecutar como administrador:
   ```cmd
   run.bat
   ```
2. O crear entorno manualmente con permisos elevados

### La aplicación se congela

**Solución**:
1. La aplicación usa llamadas asíncronas - puede haber un delay
2. Verificar en logs si hay errores de red
3. Revisar el archivo `output.log` creado por `run.bat`

---

## Actualización

### Actualizar desde Git

```cmd
git fetch origin
git pull origin main
```

### Actualizar Dependencias

```cmd
.venv\Scripts\activate
pip install -r requirements.txt --upgrade
```

---

<div align="center">

¿Aún tienes problemas? [Abre un issue](https://github.com/diegoalgg88/Enhance-Prompts-Pollinations/issues)

</div>
