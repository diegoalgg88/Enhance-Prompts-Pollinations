import requests
import json
import time
import logging
from typing import Optional, Dict, Any
from pathlib import Path

from config.config_manager import ConfigManager

class SecureAPIClient:
    """Secure API client that uses an externally loaded set of prompts."""

    def __init__(self, config: ConfigManager, logger: logging.Logger, prompts_data: Dict, history_manager=None) -> None:
        """Initializes the API client.

        Args:
            config: The application's logger.
            logger: The application's logger.
            prompts_data: The data for the prompts (including skills and phrases).
            history_manager: The history manager instance.
        """
        self.config = config
        self.logger = logger
        self.prompts_data = prompts_data
        self.history_manager = history_manager
        self.base_url: str = config.get('API', 'base_url')
        self.endpoint: str = config.get('API', 'endpoint')
        self.timeout: int = config.getint('API', 'timeout', 30)
        self.max_retries: int = config.getint('API', 'max_retries', 3)
        self.model: str = config.get('API', 'model', 'claude')
        self.logger.info(f"DEBUG: Config reported model: '{config.get('API', 'model')}'")
        self.logger.info(f"DEBUG: Initialized self.model: '{self.model}'")
        self.temperature: float = config.getfloat('API', 'temperature', 1.0)
        self.logger.info(f"Using model: {self.model} with temperature: {self.temperature}")
        self.validate_ssl: bool = config.getboolean('SECURITY', 'validate_ssl', True)
        self.last_request_time: float = 0
        self.rate_limit: int = config.getint('SECURITY', 'rate_limit', 10)
        self.min_interval: float = 60 / self.rate_limit if self.rate_limit > 0 else 0
        self.session: requests.Session = requests.Session()
        self.session.headers.update(
            {'Content-Type': 'application/json', 'User-Agent': 'PollinationsPromptEnhancer/2.5.0'})

    def _validate_input(self, prompt: str) -> bool:
        """Validates the user's input.

        Args:
            prompt: The user's input.

        Returns:
            True if the input is valid, False otherwise.
        """
        if not prompt or not prompt.strip():
            return False
        if len(prompt) > 15000:
            self.logger.warning(
                f"Prompt too long: {len(prompt)} characters")
            return False
        return True

    def _rate_limit_check(self) -> None:
        """Checks if the request is within the rate limit and waits if necessary."""
        if self.min_interval == 0:
            return
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        if time_since_last < self.min_interval:
            sleep_time = self.min_interval - time_since_last
            self.logger.info(
                f"Rate limiting: waiting {sleep_time:.2f} seconds")
            time.sleep(sleep_time)
        self.last_request_time = time.time()

    def enhance_prompt(self, prompt: str, api_token: str, selected_skills: list[str], selected_phrases: list[str]) -> Dict[str, Any]:
        """Enhances the user's prompt using the Pollinations.ai API by applying selected skills.

        Args:
            prompt: The user's prompt.
            api_token: The user's API token.
            selected_skills: List of keys for the selected skills to apply.
            selected_phrases: List of keys for the selected phrases to insert.

        Returns:
            A dictionary with the enhanced prompt or an error message.
        """
        if not self._validate_input(prompt):
            return {'success': False, 'error': 'Invalid input prompt.', 'enhanced_prompt': None}
        if not api_token or not api_token.strip():
            return {'success': False, 'error': 'API token is not configured.', 'enhanced_prompt': None}

        self._rate_limit_check()

        # 1. Apply Phrases locally
        enhanced_prompt_text = prompt.strip()
        phrases_inserted = []
        
        phrases_data = self.prompts_data.get("phrases_to_insert", {})
        for phrase_key in selected_phrases:
            phrase_text = phrases_data.get(phrase_key)
            if phrase_text:
                enhanced_prompt_text = f"{phrase_text}\n{enhanced_prompt_text}"
                phrases_inserted.append(phrase_text)

        # 2. Construct System Prompt from Skills
        system_prompt = self._construct_system_message(selected_skills)
        
        url = f"{self.base_url}{self.endpoint}"
        headers = {'Authorization': f'Bearer {api_token.strip()}', **
                   self.session.headers}
        
        payload = {
            "model": self.model, 
            "messages": [
                {"role": "system", "content": system_prompt}, 
                {"role": "user", "content": enhanced_prompt_text}
            ], 
            "max_tokens": 1200, 
            "temperature": self.temperature
        }

        for attempt in range(self.max_retries):
            try:
                self.logger.info(
                    f"Making API request with {len(selected_skills)} skills (attempt {attempt + 1}/{self.max_retries})")
                response = self.session.post(
                    url, headers=headers, json=payload, timeout=self.timeout, verify=self.validate_ssl)
                response.raise_for_status()
                data = response.json()
                self.logger.info(f"API Response: {data}")
                final_enhanced_prompt = data.get('choices', [{}])[0].get(
                    'message', {}).get('content', '').strip()
                
                if not final_enhanced_prompt:
                    return {'success': False, 'error': 'API returned an empty response.', 'enhanced_prompt': None}
                
                self.logger.info("Prompt enhanced successfully")
                
                # Save the enhanced prompt to the history
                try:
                    if self.history_manager:
                        # Use a descriptive tag for the type
                        history_type = f"Skills({len(selected_skills)})" if selected_skills else "General"
                        self.history_manager.add_entry(prompt.strip(), final_enhanced_prompt, history_type)
                except Exception as e:
                    self.logger.error(f"Failed to save enhanced prompt: {e}")
                    
                return {'success': True, 'error': None, 'enhanced_prompt': final_enhanced_prompt}
            except requests.exceptions.HTTPError as e:
                self.logger.error(
                    f"HTTP Error: {e.response.status_code} - {e.response.text}")
                if e.response.status_code == 401:
                    return {'success': False, 'error': 'Authentication failed. Check your API_TOKEN.', 'enhanced_prompt': None}
                if e.response.status_code == 429:
                    if attempt < self.max_retries - 1:
                        time.sleep(2 ** attempt)
                    continue
                return {'success': False, 'error': f'API request failed (Status: {e.response.status_code})', 'enhanced_prompt': None}
            except requests.exceptions.RequestException as e:
                self.logger.error(f"Request Exception: {e}")
                if attempt < self.max_retries - 1:
                    continue
                return {'success': False, 'error': f'Connection failed: {e}', 'enhanced_prompt': None}
            except (json.JSONDecodeError, KeyError, IndexError) as e:
                self.logger.error(f"Error processing response: {e}")
                return {'success': False, 'error': 'Invalid response format from API.', 'enhanced_prompt': None}
        return {'success': False, 'error': f'Failed after {self.max_retries} attempts.', 'enhanced_prompt': None}

    def _construct_system_message(self, selected_skills: list[str]) -> str:
        """Constructs the system prompt by combining templates of selected skills."""
        
        base_instruction = "You are a professional prompt engineer. Thoroughly apply EVERY prompt engineering technique listed below. Use these techniques to enhance the original prompt provided, ensuring the enhancement is clear and effective. Provide ONLY the improved version of the prompt without any additional commentary or explanations."
        
        if not selected_skills:
            return "You are a helpful AI assistant that improves user prompts. Please improve the following prompt to be more clear and effective."
        
        skills_content = []
        skills_data = self.prompts_data.get("skills", {})
        
        for skill_key in selected_skills:
            skill_info = skills_data.get(skill_key)
            if skill_info and "template" in skill_info:
                skills_content.append(f"--- Technique: {skill_key} ---\n{skill_info['template']}")
            else:
                 self.logger.warning(f"Skill '{skill_key}' not found or missing template.")

        combined_skills = "\n\n".join(skills_content)
        
        return f"{base_instruction}\n\n[Prompt Engineering Techniques to Apply]\n{combined_skills}"

    def __del__(self) -> None:
        if hasattr(self, 'session'):
            self.session.close()
