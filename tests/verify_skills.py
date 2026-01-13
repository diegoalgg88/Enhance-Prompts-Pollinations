import json
import logging
import os
from pathlib import Path
from config.config_manager import ConfigManager
from core.api_client import SecureAPIClient
from dotenv import load_dotenv

def setup_test_env():
    # Setup Logger
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("TestLogger")
    
    # Load Config
    script_dir = Path(__file__).parent.resolve()
    config_path = script_dir / "config.ini"
    config = ConfigManager(str(config_path))
    
    # Load Prompts
    prompts_path = script_dir / "config" / "prompts.json"
    with open(prompts_path, 'r', encoding='utf-8') as f:
        prompts_data = json.load(f)
        
    # Load Token
    dotenv_path = script_dir / '.env'
    load_dotenv(dotenv_path=dotenv_path)
    api_token = os.getenv("API_TOKEN")
    
    return config, logger, prompts_data, api_token

def test_enhancement():
    config, logger, prompts_data, api_token = setup_test_env()
    
    if not api_token:
        print("SKIPPING REAL API CALL: No API Token found.")
        return

    client = SecureAPIClient(config, logger, prompts_data)
    
    # Test Data
    test_prompt = "Write a python function to calculate fibonacci."
    selected_skills = ["no_politeness", "coding"] # 'coding' doesn't exist in skills, testing fallback
    # Actually 'coding' is not a skill key I added. I added keys like 'no_politeness', 'affirmative_sentencing'.
    # Let's use valid keys.
    selected_skills = ["no_politeness", "imperative_task"]
    selected_phrases = ["step_by_step"]
    
    print(f"Original Prompt: {test_prompt}")
    print(f"Skills: {selected_skills}")
    print(f"Phrases: {selected_phrases}")
    
    # Mock the API call if you don't want to actually hit the network, 
    # but here we want to verify the system prompt construction and effective call if possible.
    # For safety, I will inspect the constructed system prompt via a temporary subclass or just run it.
    
    # Let's just run it and see if it crashes or returns a result.
    result = client.enhance_prompt(test_prompt, api_token, selected_skills, selected_phrases)
    
    print("\n--- RESULT ---")
    if result['success']:
        print("SUCCESS!")
        print(f"Enhanced Prompt: {result['enhanced_prompt']}")
    else:
        print(f"FAILURE: {result['error']}")

if __name__ == "__main__":
    test_enhancement()
