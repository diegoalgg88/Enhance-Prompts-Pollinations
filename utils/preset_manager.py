import json
from pathlib import Path
from typing import Dict, Any, Optional

class PresetManager:
    """Manages user configuration presets for skills and phrases."""

    def __init__(self, presets_file: str = "config/user_presets.json"):
        """Initialize the preset manager.
        
        Args:
            presets_file: Relative path to the presets file.
        """
        # Resolve absolute path properly
        base_path = Path(__file__).parent.parent
        self.presets_file = base_path / presets_file
        self.presets: Dict[str, Dict[str, Any]] = self._load_presets()

    def _load_presets(self) -> Dict[str, Dict[str, Any]]:
        """Load presets from file."""
        if self.presets_file.exists():
            try:
                with open(self.presets_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading presets: {e}")
                return {}
        return {}

    def save_preset(self, name: str, skills: list[str], phrases: list[str]) -> bool:
        """Save a new preset or overwrite existing one.
        
        Args:
            name: Name of the preset.
            skills: List of selected skills keys.
            phrases: List of selected phrases keys.
            
        Returns:
            True if successful, False otherwise.
        """
        self.presets[name] = {
            "skills": skills,
            "phrases": phrases
        }
        return self._save_to_file()

    def delete_preset(self, name: str) -> bool:
        """Delete a preset by name.
        
        Args:
            name: Name of the preset to delete.
            
        Returns:
            True if successful, False otherwise.
        """
        if name in self.presets:
            del self.presets[name]
            return self._save_to_file()
        return False

    def get_preset(self, name: str) -> Optional[Dict[str, Any]]:
        """Get a preset by name.
        
        Args:
            name: Name of the preset.
            
        Returns:
            Dictionary with skills and phrases, or None if not found.
        """
        return self.presets.get(name)

    def get_all_names(self) -> list[str]:
        """Get list of all preset names."""
        return list(self.presets.keys())

    def _save_to_file(self) -> bool:
        """Save current presets to file."""
        try:
            # Atomic write
            temp_path = self.presets_file.with_suffix('.tmp')
            # Ensure directory exists
            self.presets_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(self.presets, f, ensure_ascii=False, indent=2)
            temp_path.replace(self.presets_file)
            return True
        except IOError as e:
            print(f"Error saving presets: {e}")
            return False
