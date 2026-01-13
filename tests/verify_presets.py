from utils.preset_manager import PresetManager
import os

def test_presets():
    print("Testing PresetManager...")
    pm = PresetManager("config/test_presets.json")
    
    # Test Save
    print("Testing Save...")
    pm.save_preset("TestPreset", ["skill_1", "skill_2"], ["phrase_1"])
    
    # Test Get
    print("Testing Get...")
    preset = pm.get_preset("TestPreset")
    assert preset is not None
    assert "skill_1" in preset["skills"]
    assert "phrase_1" in preset["phrases"]
    print("Get OK.")
    
    # Test Load (Reload from file)
    print("Testing Persistence...")
    pm2 = PresetManager("config/test_presets.json")
    preset2 = pm2.get_preset("TestPreset")
    assert preset2 is not None
    print("Persistence OK.")
    
    # Test Delete
    print("Testing Delete...")
    pm.delete_preset("TestPreset")
    assert pm.get_preset("TestPreset") is None
    print("Delete OK.")
    
    # Cleanup
    if os.path.exists(pm.presets_file):
        os.remove(pm.presets_file)

    print("All tests passed.")

if __name__ == "__main__":
    test_presets()
