#!/usr/bin/env python3
"""
Suite de Tests Comprehensiva para Pollinations.ai Prompt Enhancer
==================================================================

Esta suite de tests verifica todos los componentes principales de la aplicación:
- Configuración
- Cliente API
- Gestión de Presets
- Historial de Prompts
- Habilidades y Frases
- Integración completa

Ejecutar con: python tests/test_comprehensive.py
"""

import os
import sys
import json
import tempfile
import logging
from pathlib import Path
from unittest.mock import patch, MagicMock
from unittest import TestCase, main

# Añadir el directorio raíz al path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# Importar módulos de la aplicación
from config.config_manager import ConfigManager
from core.api_client import SecureAPIClient
from utils.preset_manager import PresetManager
from utils.prompt_history import PromptHistoryManager
from utils.logger import Logger


class TestConfigManager(TestCase):
    """Tests para el gestor de configuración"""

    def test_config_creation_and_defaults(self):
        """Test de creación de configuración con valores por defecto"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = Path(tmp_dir) / "test_config.ini"
            config = ConfigManager(str(config_file))

            # Verificar valores por defecto
            self.assertEqual(
                config.get("API", "base_url"), "https://gen.pollinations.ai"
            )
            self.assertEqual(config.getint("API", "timeout"), 30)
            self.assertEqual(config.getint("API", "max_retries"), 3)
            # Valor por defecto del config manager
            self.assertEqual(config.get("API", "model"), "openai")

    def test_config_override(self):
        """Test de sobrescritura de configuración"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = Path(tmp_dir) / "test_config.ini"

            # Crear configuración con valores personalizados
            config = ConfigManager(str(config_file))
            config.config["API"] = {
                "base_url": "https://test.api.com",
                "timeout": "60",
                "model": "test-model",
            }
            config.save_config()

            # Recargar y verificar
            config2 = ConfigManager(str(config_file))
            self.assertEqual(config2.get("API", "base_url"), "https://test.api.com")
            self.assertEqual(config2.getint("API", "timeout"), 60)
            self.assertEqual(config2.get("API", "model"), "test-model")


class TestPresetManager(TestCase):
    """Tests para el gestor de presets"""

    def test_preset_crud_operations(self):
        """Test completo de operaciones CRUD de presets"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "test_presets.json"
            pm = PresetManager(str(presets_file))

            # Test Create
            skills = ["no_politeness", "imperative_task"]
            phrases = ["step_by_step", "detailed_writing"]
            self.assertTrue(pm.save_preset("TestPreset", skills, phrases))

            # Test Read
            preset = pm.get_preset("TestPreset")
            self.assertIsNotNone(preset)
            if preset:
                self.assertEqual(set(preset["skills"]), set(skills))
                self.assertEqual(set(preset["phrases"]), set(phrases))

            # Test Update
            new_skills = ["role_assignment", "task_decomposition"]
            pm.save_preset("TestPreset", new_skills, [])
            updated_preset = pm.get_preset("TestPreset")
            self.assertIsNotNone(updated_preset)
            if updated_preset:
                self.assertEqual(set(updated_preset["skills"]), set(new_skills))
                self.assertEqual(updated_preset["phrases"], [])

            # Test List
            names = pm.get_all_names()
            self.assertIn("TestPreset", names)
            self.assertEqual(len(names), 1)

            # Test Delete
            self.assertTrue(pm.delete_preset("TestPreset"))
            self.assertIsNone(pm.get_preset("TestPreset"))
            self.assertEqual(pm.get_all_names(), [])

    def test_preset_persistence(self):
        """Test de persistencia de presets"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            presets_file = Path(tmp_dir) / "test_presets.json"

            # Crear y guardar preset
            pm1 = PresetManager(str(presets_file))
            pm1.save_preset("PersistentTest", ["skill1"], ["phrase1"])

            # Cargar en nueva instancia
            pm2 = PresetManager(str(presets_file))
            preset = pm2.get_preset("PersistentTest")
            self.assertIsNotNone(preset)
            if preset:
                self.assertEqual(preset["skills"], ["skill1"])
                self.assertEqual(preset["phrases"], ["phrase1"])


class TestPromptHistoryManager(TestCase):
    """Tests para el gestor de historial de prompts"""

    def test_history_crud_operations(self):
        """Test completo de operaciones CRUD del historial"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            history_file = Path(tmp_dir) / "test_history.json"
            hm = PromptHistoryManager(str(history_file))

            # Test Add
            original = "Original prompt test"
            enhanced = "Enhanced prompt test"
            prompt_type = "TestType"

            hm.add_entry(original, enhanced, prompt_type)

            # Test Get All
            history = hm.get_history()
            self.assertEqual(len(history), 1)
            entry = history[0]
            self.assertEqual(entry["original_prompt"], original)
            self.assertEqual(entry["enhanced_prompt"], enhanced)
            self.assertEqual(entry["prompt_type"], prompt_type)
            self.assertEqual(entry["id"], 1)

            # Test Add More Entries
            hm.add_entry("Original 2", "Enhanced 2", "Type2")
            history = hm.get_history()
            self.assertEqual(len(history), 2)
            self.assertEqual(history[1]["id"], 2)

            # Test Favorites
            self.assertTrue(hm.toggle_favorite(1))  # Toggle to favorite
            favorites = hm.get_history(include_favorites_only=True)
            self.assertEqual(len(favorites), 1)
            self.assertEqual(favorites[0]["id"], 1)
            self.assertTrue(favorites[0]["is_favorite"])

            # Test Delete
            self.assertTrue(hm.delete_entry(1))
            history = hm.get_history()
            self.assertEqual(len(history), 1)
            self.assertEqual(history[0]["id"], 1)  # IDs reindexed

    def test_history_clear(self):
        """Test de limpieza del historial"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            history_file = Path(tmp_dir) / "test_history.json"
            hm = PromptHistoryManager(str(history_file))

            # Añadir entradas
            hm.add_entry("Test1", "Result1", "Type1")
            hm.add_entry("Test2", "Result2", "Type2")

            self.assertEqual(len(hm.get_history()), 2)

            # Limpiar historial
            hm.clear_history()
            self.assertEqual(len(hm.get_history()), 0)


class TestSecureAPIClient(TestCase):
    """Tests para el cliente API seguro"""

    def setUp(self):
        """Setup para tests de API"""
        # Configuración mínima para tests
        self.test_prompts_data = {
            "skills": {
                "no_politeness": {
                    "description": "Remove polite phrases",
                    "template": "Template with {prompt}",
                },
                "imperative_task": {
                    "description": "Use imperative language",
                    "template": "Imperative template with {prompt}",
                },
            },
            "phrases_to_insert": {
                "step_by_step": "Take a deep breath and work on this step by step."
            },
        }

        # Mock de configuración
        self.mock_config = MagicMock()
        self.mock_config.get.return_value = "https://test.api.com"
        self.mock_config.getint.return_value = 30
        self.mock_config.getfloat.return_value = 1.0
        self.mock_config.getboolean.return_value = True

        self.logger = Logger.setup_logger("TestLogger", logging.DEBUG)

    def test_system_prompt_construction(self):
        """Test de construcción de prompts del sistema"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        # Test sin habilidades
        system_prompt = client._construct_system_message([])
        self.assertIn("helpful AI assistant", system_prompt)

        # Test con habilidades
        system_prompt = client._construct_system_message(
            ["no_politeness", "imperative_task"]
        )
        self.assertIn("no_politeness", system_prompt)
        self.assertIn("imperative_task", system_prompt)
        self.assertIn("Template with", system_prompt)
        self.assertIn("Imperative template", system_prompt)

    def test_input_validation(self):
        """Test de validación de entrada"""
        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        # Test prompt vacío
        self.assertFalse(client._validate_input(""))
        self.assertFalse(client._validate_input("   "))
        # Simular None convirtiéndolo a string vacío
        self.assertFalse(client._validate_input(""))

        # Test prompt válido
        self.assertTrue(client._validate_input("Valid prompt"))

        # Test prompt muy largo
        long_prompt = "x" * 16000
        self.assertFalse(client._validate_input(long_prompt))

        # Test prompt normal
        normal_prompt = "x" * 1000
        self.assertTrue(client._validate_input(normal_prompt))

    @patch("core.api_client.requests.Session")
    def test_api_call_success(self, mock_session):
        """Test de llamada API exitosa"""
        # Configurar mock de respuesta
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "choices": [{"message": {"content": "Enhanced prompt result"}}]
        }
        mock_response.raise_for_status.return_value = None
        mock_session_instance = MagicMock()
        mock_session_instance.post.return_value = mock_response
        mock_session.return_value = mock_session_instance

        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        # Test llamada exitosa
        result = client.enhance_prompt(
            "Test prompt", "test-token", ["no_politeness"], ["step_by_step"]
        )

        self.assertTrue(result["success"])
        self.assertEqual(result["enhanced_prompt"], "Enhanced prompt result")
        self.assertIsNone(result["error"])

    @patch("core.api_client.requests.Session")
    def test_api_call_authentication_error(self, mock_session):
        """Test de error de autenticación"""
        from requests.exceptions import HTTPError

        # Configurar mock de error 401
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.text = "Unauthorized"

        mock_http_error = HTTPError()
        mock_http_error.response = mock_response

        mock_session_instance = MagicMock()
        mock_session_instance.post.side_effect = mock_http_error
        mock_session.return_value = mock_session_instance

        client = SecureAPIClient(self.mock_config, self.logger, self.test_prompts_data)

        result = client.enhance_prompt("Test prompt", "invalid-token", [], [])

        self.assertFalse(result["success"])
        self.assertIn("Authentication failed", result["error"])


class TestIntegration(TestCase):
    """Tests de integración completa"""

    def test_complete_workflow(self):
        """Test de flujo completo de la aplicación"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            # Configurar todos los componentes
            config_file = Path(tmp_dir) / "config.ini"
            presets_file = Path(tmp_dir) / "user_presets.json"
            history_file = Path(tmp_dir) / "prompt_history.json"

            # Crear configuración
            config = ConfigManager(str(config_file))
            config.config["API"]["timeout"] = "5"  # Timeout reducido para tests
            config.save_config()

            # Crear managers
            preset_manager = PresetManager(str(presets_file))
            history_manager = PromptHistoryManager(str(history_file))
            logger = Logger.setup_logger("IntegrationTest", logging.DEBUG)

            # Cargar datos de prompts reales
            prompts_file = Path(__file__).parent.parent / "config" / "prompts.json"
            with open(prompts_file, "r", encoding="utf-8") as f:
                prompts_data = json.load(f)

            # Test guardar y cargar preset
            preset_manager.save_preset(
                "IntegrationTest",
                ["no_politeness", "role_assignment"],
                ["step_by_step"],
            )

            preset = preset_manager.get_preset("IntegrationTest")
            self.assertIsNotNone(preset)
            if preset:
                self.assertIn("no_politeness", preset["skills"])
                self.assertIn("step_by_step", preset["phrases"])

            # Test cliente API (mockeado para evitar llamadas reales)
            with patch("core.api_client.requests.Session") as mock_session:
                mock_response = MagicMock()
                mock_response.json.return_value = {
                    "choices": [
                        {"message": {"content": "Enhanced: Professional prompt result"}}
                    ]
                }
                mock_response.raise_for_status.return_value = None
                mock_session_instance = MagicMock()
                mock_session_instance.post.return_value = mock_response
                mock_session.return_value = mock_session_instance

                api_client = SecureAPIClient(
                    config, logger, prompts_data, history_manager
                )

                result = api_client.enhance_prompt(
                    "Write a sales email",
                    "test-token",
                    ["no_politeness"],
                    ["step_by_step"],
                )

                self.assertTrue(result["success"])
                self.assertIn("Enhanced:", result["enhanced_prompt"])

                # Verificar que se guardó en historial
                history = history_manager.get_history()
                self.assertEqual(len(history), 1)
                self.assertEqual(history[0]["original_prompt"], "Write a sales email")
                self.assertIn("Enhanced:", history[0]["enhanced_prompt"])


class TestPromptsDataValidation(TestCase):
    """Tests de validación de datos de prompts"""

    def test_prompts_json_structure(self):
        """Test de estructura del archivo prompts.json"""
        prompts_file = Path(__file__).parent.parent / "config" / "prompts.json"

        self.assertTrue(prompts_file.exists(), "prompts.json no encontrado")

        with open(prompts_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Verificar estructura principal
        self.assertIn("prompts", data, "Sección 'prompts' no encontrada")
        self.assertIn("skills", data, "Sección 'skills' no encontrada")
        self.assertIn(
            "phrases_to_insert", data, "Sección 'phrases_to_insert' no encontrada"
        )

        # Verificar categorías de prompts
        required_categories = [
            "General",
            "Image",
            "Coding",
            "New Project",
            "Python Programmer",
        ]
        for category in required_categories:
            self.assertIn(
                category, data["prompts"], f"Categoría '{category}' no encontrada"
            )
            self.assertIn(
                "description",
                data["prompts"][category],
                (f"Description no encontrada en '{category}'"),
            )
            self.assertIn(
                "guidelines",
                data["prompts"][category],
                (f"Guidelines no encontradas en '{category}'"),
            )
            self.assertIsInstance(
                data["prompts"][category]["guidelines"],
                list,
                (f"Guidelines debe ser lista en '{category}'"),
            )

        # Verificar habilidades
        self.assertGreaterEqual(
            len(data["skills"]), 10, "Deben existir al menos 10 habilidades"
        )

        for skill_key, skill_data in data["skills"].items():
            self.assertIn(
                "description",
                skill_data,
                (f"Description no encontrada en skill '{skill_key}'"),
            )
            self.assertIn(
                "template",
                skill_data,
                (f"Template no encontrado en skill '{skill_key}'"),
            )
            self.assertIn(
                "{prompt}",
                skill_data["template"],
                (f"Template de '{skill_key}' debe contener {{prompt}}"),
            )

        # Verificar frases
        self.assertGreaterEqual(
            len(data["phrases_to_insert"]), 5, "Deben existir al menos 5 frases"
        )

        for phrase_key, phrase_text in data["phrases_to_insert"].items():
            (
                self.assertIsInstance(phrase_text, str),
                f"Frase '{phrase_key}' debe ser string",
            )
            self.assertGreater(
                len(phrase_text.strip()),
                0,
                (f"Frase '{phrase_key}' no puede estar vacía"),
            )


if __name__ == "__main__":
    main()
