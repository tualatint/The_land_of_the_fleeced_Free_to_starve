# -*- coding: utf-8 -*-
"""
Interactive test script for game
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import Game

def test_interactive():
    """Test game with simulated input"""
    print("Testing interactive game flow...")

    # Create game instance
    game = Game()

    # Mock input for character selection
    import builtins
    original_input = builtins.input

    # Simulate user choosing character 1
    input_values = ["1", "1", "1", "1"]  # Character choice + 3 actions
    input_index = 0

    def mock_input(prompt=""):
        nonlocal input_index
        if input_index < len(input_values):
            value = input_values[input_index]
            input_index += 1
            print(f"{prompt}{value}")
            return value
        return "q"

    builtins.input = mock_input

    try:
        # Run game with mocked input
        game.run()
        print("✅ Interactive test completed successfully!")
    except Exception as e:
        print(f"❌ Interactive test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Restore original input
        builtins.input = original_input

if __name__ == "__main__":
    test_interactive()