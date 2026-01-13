#!/usr/bin/env python3
"""
Tests de Unidad para Componentes Individuales
============================================

Tests específicos para cada componente de la aplicación.
"""

import sys
import json
import tempfile
import logging
from pathlib import Path
from unittest.mock import patch, MagicMock
from unittest import TestCase, main

# Añadir el directorio raíz al path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from config.config_manager import ConfigManager
from core.api_client import SecureAPIClient
from utils.preset_manager import PresetManager
from utils.prompt_history import PromptHistoryManager
from utils.logger import Logger


class TestConfigManagerUnit(TestCase):
    """Tests unitarios para ConfigManager"""

    def test_config_initialization(self):
        """Test de inicialización de configuración"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = Path(tmp_dir) / "config.ini"
            config = ConfigManager(str(config_file))

            # Verificar secciones existen
            self.assertTrue(config.config.has_section("API"))
            self.assertTrue(config.config.has_section("APP"))
            self.assertTrue(config.config.has_section("SECURITY"))

            # Verificar valores por defecto
            self.assertEqual(
                config.get("API", "base_url"), "https://gen.pollinations.ai"
            )
            self.assertEqual(config.getint("API", "timeout"), 30)
            self.assertEqual(config.getboolean("SECURITY", "validate_ssl"), True)

    def test_config_get_methods(self):
        """Test de métodos get con diferentes tipos"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = Path(tmp_dir) / "config.ini"
            config = ConfigManager(str(config_file))

            # Test get string
            self.assertIsInstance(config.get("API", "base_url"), str)

            # Test get int
            self.assertIsInstance(config.getint("API", "timeout"), int)
            self.assertEqual(config.getint("API", "timeout"), 30)

            # Test get boolean
            self.assertIsInstance(config.getboolean("SECURITY", "validate_ssl"), bool)
            self.assertEqual(config.getboolean("SECURITY", "validate_ssl"), True)

            # Test get float
            self.assertIsInstance(config.getfloat("API", "temperature"), float)
            # El valor por defecto es 1.0 en el config manager
            self.assertEqual(config.getfloat("API", "temperature", 1.0), 1.0)

    def test_config_fallback_values(self):
        """Test de valores fallback"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = Path(tmp_dir) / "config.ini"
            config = ConfigManager(str(config_file))

            # Test fallback para valor inexistente
            self.assertEqual(config.get("NONEXISTENT", "key", "default"), "default")
            self.assertEqual(config.getint("NONEXISTENT", "key", 42), 42)
            self.assertEqual(config.getboolean("NONEXISTENT", "key", True), True)
            self.assertEqual(config.getfloat("NONEXISTENT", "key", 3.14), 3.14)


class TestPresetManagerUnit(TestCase):
    """Tests unitarios para PresetManager"""

    def test_preset_manager_initialization(self):
        """Test de inicialización del gestor de presets"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "presets.json"
            pm = PresetManager(str(presets_file))

            self.assertEqual(pm.presets_file, Path(presets_file).resolve())
            self.assertIsInstance(pm.presets, dict)

    def test_save_preset_validation(self):
        """Test de validación al guardar presets"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "presets.json"
            pm = PresetManager(str(presets_file))

            # Test guardar preset válido
            result = pm.save_preset("ValidPreset", ["skill1"], ["phrase1"])
            self.assertTrue(result)

            # Test estructura del preset guardado
            preset = pm.get_preset("ValidPreset")
            self.assertIsNotNone(preset)
            if preset is not None:
                self.assertIsInstance(preset, dict)
                self.assertIn("skills", preset)
                self.assertIn("phrases", preset)
                self.assertEqual(preset["skills"], ["skill1"])
                self.assertEqual(preset["phrases"], ["phrase1"])

    def test_get_nonexistent_preset(self):
        """Test de obtención de preset inexistente"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "presets.json"
            pm = PresetManager(str(presets_file))

            # Debe retornar None para preset inexistente
            result = pm.get_preset("NonExistent")
            self.assertIsNone(result)

    def test_delete_nonexistent_preset(self):
        """Test de eliminación de preset inexistente"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "presets.json"
            pm = PresetManager(str(presets_file))

            # Debe retornar False para preset inexistente
            self.assertFalse(pm.delete_preset("NonExistent"))


class TestPromptHistoryManagerUnit(TestCase):
    """Tests unitarios para PromptHistoryManager"""

    def test_history_manager_initialization(self):
        """Test de inicialización del gestor de historial"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            history_file = Path(tmp_dir) / "history.json"
            hm = PromptHistoryManager(str(history_file))

            self.assertEqual(hm.history_file, Path("history.json"))
            self.assertEqual(hm.history_dir, Path("logs"))
            self.assertIsInstance(hm.history, list)

    def test_add_entry_structure(self):
        """Test de estructura de entradas añadidas"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            history_file = Path(tmp_dir) / "history.json"
            hm = PromptHistoryManager(str(history_file))

            original = "Test original"
            enhanced = "Test enhanced"
            prompt_type = "TestCategory"

            hm.add_entry(original, enhanced, prompt_type)

            history = hm.get_history()
            self.assertEqual(len(history), 1)

            entry = history[0]
            self.assertIsInstance(entry, dict)
            self.assertIn("id", entry)
            self.assertIn("timestamp", entry)
            self.assertIn("original_prompt", entry)
            self.assertIn("enhanced_prompt", entry)
            self.assertIn("prompt_type", entry)
            self.assertIn("is_favorite", entry)

            self.assertEqual(entry["original_prompt"], original)
            self.assertEqual(entry["enhanced_prompt"], enhanced)
            self.assertEqual(entry["prompt_type"], prompt_type)
            self.assertEqual(entry["is_favorite"], False)  # Valor por defecto

    def test_toggle_favorite_nonexistent(self):
        """Test de toggle favorite para ID inexistente"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            history_file = Path(tmp_dir) / "history.json"
            hm = PromptHistoryManager(str(history_file))

            # Debe retornar False para ID inexistente
            self.assertFalse(hm.toggle_favorite(999))


class TestSecureAPIClientUnit(TestCase):
    """Tests unitarios para SecureAPIClient"""

    def setUp(self):
        """Setup para tests de API client"""
        self.test_prompts_data = {
            "skills": {
                "test_skill": {
                    "description": "Test skill",
                    "template": "Template: {prompt}",
                }
            },
            "phrases_to_insert": {"test_phrase": "Test phrase content"},
        }

        self.mock_config = MagicMock()
        self.mock_config.get.return_value = "https://test.api.com"
        self.mock_config.getint.return_value = 30
        self.mock_config.getfloat.return_value = 1.0
        self.mock_config.getboolean.return_value = True

        self.logger = Logger.setup_logger("UnitTestLogger", logging.DEBUG)

    def test_api_client_initialization(self):
        """Test de inicialización del cliente API"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        self.assertEqual(client.config, self.mock_config)
        self.assertEqual(client.logger, self.logger)
        self.assertEqual(client.prompts_data, self.test_prompts_data)
        self.assertEqual(client.base_url, "https://test.api.com")
        self.assertTrue(hasattr(client, "session"))

    def test_construct_empty_system_message(self):
        """Test de construcción de mensaje del sistema vacío"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        system_message = client._construct_system_message([])
        self.assertIn("helpful AI assistant", system_message)
        self.assertNotIn("professional prompt engineer", system_message)

    def test_construct_system_message_with_skills(self):
        """Test de construcción de mensaje del sistema con habilidades"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        system_message = client._construct_system_message(["test_skill"])
        self.assertIn("professional prompt engineer", system_message)
        self.assertIn("Template: {prompt}", system_message)
        self.assertIn("test_skill", system_message)

    def test_construct_system_message_missing_skill(self):
        """Test de construcción con habilidad inexistente"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        # No debe fallar con habilidad inexistente
        system_message = client._construct_system_message(["nonexistent_skill"])
        self.assertIn("professional prompt engineer", system_message)
        # Debe mostrar warning pero continuar

    def test_validate_input_edge_cases(self):
        """Test de validación de entrada con casos límite"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        # Test exactamente 15000 caracteres (límite)
        boundary_prompt = "x" * 15000
        self.assertTrue(client._validate_input(boundary_prompt))

        # Test 15001 caracteres (excede límite)
        long_prompt = "x" * 15001
        self.assertFalse(client._validate_input(long_prompt))

        # Test solo espacios
        self.assertFalse(client._validate_input("   \n\t  "))

        # Test caracteres especiales
        special_chars = "Test with ñáéíóú 好 π ∑ ∫"
        self.assertTrue(client._validate_input(special_chars))

        # Test string vacío
        self.assertFalse(client._validate_input(""))

        # Test string con None (simulando entrada vacía)
        self.assertFalse(client._validate_input(""))


if __name__ == "__main__":
    main()
