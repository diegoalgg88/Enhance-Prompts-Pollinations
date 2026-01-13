"""
Pollinations.ai Prompt Enhancer

A secure, robust GUI application for enhancing text prompts using the Pollinations.ai API,
featuring a dynamic UI with categorical enhancement based on an external JSON file.

Author: Enhanced by AI Assistant
Version: 2.5.0 (External JSON Prompts and Dynamic UI)
License: MIT
"""

import tkinter as tk
from tkinter import messagebox
import json
import os
import sys
from pathlib import Path

from config.config_manager import ConfigManager
from utils.logger import Logger
from utils.prompt_history import PromptHistoryManager
from utils.preset_manager import PresetManager
from core.gui import PromptEnhancerGUI

# Try to import dotenv, provide instructions if it is missing
try:
    from dotenv import load_dotenv
except ImportError:
    print("Error: La librería 'python-dotenv' es requerida.")
    print("Por favor instálala usando: pip install python-dotenv")
    sys.exit(1)

def main():
    """Main function to set up and run the application."""
    script_dir = Path(__file__).parent
    dotenv_path = script_dir / '.env'
    if not dotenv_path.exists():
        root_msg = tk.Tk()
        root_msg.withdraw()
        messagebox.showerror("Error de Configuración",
                             "Archivo '.env' no encontrado.\n\nPor favor crea un archivo '.env' con tu token.")
        root_msg.destroy()
        return
    load_dotenv(dotenv_path=dotenv_path)
    api_token = os.getenv("API_TOKEN")
    if not api_token or api_token == "your-api-token":
        root_msg = tk.Tk()
        root_msg.withdraw()
        messagebox.showerror("Error de Configuración",
                             "API_TOKEN no encontrado o no configurado en el archivo .env.\n\nPor favor crea un archivo '.env' con tu token.")
        root_msg.destroy()
        return


    # Load prompts from the JSON file
    prompts_path = script_dir / "config" / "prompts.json"
    if not prompts_path.exists():
        root_msg = tk.Tk()
        root_msg.withdraw()
        messagebox.showerror(
            "Error de Archivo", "El archivo 'prompts.json' no fue encontrado.\nAsegúrate de que el archivo esté en el mismo directorio que el script.")
        root_msg.destroy()
        return

    try:
        with open(prompts_path, 'r', encoding='utf-8') as f:
            prompts_data = json.load(f)
        if not prompts_data:
            raise ValueError(
                "El archivo JSON está vacío.")
    except (json.JSONDecodeError, ValueError) as e:
        root_msg = tk.Tk()
        root_msg.withdraw()
        messagebox.showerror(
            "Error JSON", f"Error leyendo o procesando 'prompts.json':\n\n{e}")
        root_msg.destroy()
        return

    config_path = script_dir / "config.ini"
    config = ConfigManager(str(config_path))
    logger = Logger.setup_logger("PromptEnhancer")
    history_manager = PromptHistoryManager()
    preset_manager = PresetManager()

    try:
        app = PromptEnhancerGUI(config, logger, api_token, prompts_data, history_manager, preset_manager)
        app.run()
    except Exception as e:
        logger.critical(f"A critical error occurred: {e}", exc_info=True)
        root_msg = tk.Tk()
        root_msg.withdraw()
        messagebox.showerror(
            "Error Fatal", f"Ocurrió un error crítico y la aplicación debe cerrarse:\n\n{e}")
        root_msg.destroy()


if __name__ == "__main__":
    main()
