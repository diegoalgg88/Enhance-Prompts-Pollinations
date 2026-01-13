import json
import os
from datetime import datetime
from typing import List, Dict, Any
from pathlib import Path

class PromptHistoryManager:
    """Manages the history of enhanced prompts with persistence."""
    
    def __init__(self, history_file: str = "prompt_history.json"):
        """Initialize the history manager.
        
        Args:
            history_file: Path to the history file.
        """
        self.history_file = Path(history_file)
        self.history_dir = Path("logs")
        self.history_dir.mkdir(exist_ok=True)
        self.full_path = self.history_dir / self.history_file
        self.history = self._load_history()
    
    def _load_history(self) -> List[Dict[str, Any]]:
        """Load history from file.
        
        Returns:
            List of prompt history entries.
        """
        if self.full_path.exists():
            try:
                with open(self.full_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading history: {e}")
                return []
        return []
    
    def _save_history(self) -> None:
        """Save history to file."""
        try:
            # Atomic write pattern to prevent data corruption
            temp_path = self.full_path.with_suffix('.tmp')
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
            temp_path.replace(self.full_path)
        except IOError as e:
            print(f"Error saving history: {e}")
    
    def add_entry(self, original_prompt: str, enhanced_prompt: str, prompt_type: str, is_favorite: bool = False) -> None:
        """Add a new entry to the history.
        
        Args:
            original_prompt: The original user prompt.
            enhanced_prompt: The AI-enhanced prompt.
            prompt_type: The type of prompt enhancement used.
            is_favorite: Whether the prompt is marked as favorite.
        """
        entry = {
            "id": len(self.history) + 1,
            "timestamp": datetime.now().isoformat(),
            "original_prompt": original_prompt,
            "enhanced_prompt": enhanced_prompt,
            "prompt_type": prompt_type,
            "is_favorite": is_favorite
        }
        self.history.append(entry)
        self._save_history()
    
    def get_history(self, include_favorites_only: bool = False) -> List[Dict[str, Any]]:
        """Get prompt history.
        
        Args:
            include_favorites_only: If True, return only favorite prompts.
            
        Returns:
            List of prompt history entries.
        """
        if include_favorites_only:
            return [entry for entry in self.history if entry.get("is_favorite", False)]
        return self.history
    
    def toggle_favorite(self, entry_id: int) -> bool:
        """Toggle favorite status of an entry.
        
        Args:
            entry_id: The ID of the entry to toggle.
            
        Returns:
            New favorite status.
        """
        for entry in self.history:
            if entry.get("id") == entry_id:
                entry["is_favorite"] = not entry.get("is_favorite", False)
                self._save_history()
                return entry["is_favorite"]
        return False
    
    def delete_entry(self, entry_id: int) -> bool:
        """Delete an entry from history.
        
        Args:
            entry_id: The ID of the entry to delete.
            
        Returns:
            True if entry was deleted, False otherwise.
        """
        for i, entry in enumerate(self.history):
            if entry.get("id") == entry_id:
                del self.history[i]
                # Re-index entries
                for j, e in enumerate(self.history):
                    e["id"] = j + 1
                self._save_history()
                return True
        return False
    
    def clear_history(self) -> None:
        """Clear all history."""
        self.history = []
        self._save_history()