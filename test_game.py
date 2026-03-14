# -*- coding: utf-8 -*-
"""
Test script for game logic (non-interactive)
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import GameState, Character
from systems import EventSystem, EndingSystem, EconomySystem

def test_economy_system():
    """Test economy system logic"""
    print("Testing EconomySystem...")
    economy = EconomySystem()

    # Test get_all_actions
    all_actions = economy.actions
    print(f"Total actions loaded: {len(all_actions)}")

    # Create a state
    state = GameState()
    state.stamina = 80
    state.sanity = 60
    state.hunger = 0
    state.money = 1000
    state.location = "自由港"

    # Test get_available_actions
    available = economy.get_available_actions(state)
    print(f"Available actions: {len(available)}")
    for action in available[:5]:
        print(f"  - {action.name} (${action.money_min}-${action.money_max})")

    # Test perform_action
    print("\nTesting perform_action...")
    state.actions_left = 3
    success, result, effects = economy.perform_action(state, "dishwasher")
    print(f"Success: {success}")
    print(f"Result: {result}")
    print(f"Effects: {effects}")
    print(f"New money: ${state.money}, Stamina: {state.stamina}, Sanity: {state.sanity}")

    # Test daily update
    print("\nTesting daily update...")
    state.debt = 10000
    state.hunger = 0
    economy.update_daily(state)
    print(f"Debt after interest: ${state.debt}")
    print(f"Hunger after growth: {state.hunger}")

def test_ending_system():
    """Test ending system"""
    print("\nTesting EndingSystem...")
    ending_system = EndingSystem()

    state = GameState()
    state.day = 90
    state.debt = 50000
    state.hunger = 95
    state.stamina = 10
    state.sanity = 10

    ending = ending_system.check_ending(state)
    if ending:
        print(f"Ending triggered: {ending.name}")
        print(f"Type: {ending.ending_type}")
        lecture = ending_system.get_lecture(ending)
        print(f"Lecture: {lecture[:100]}...")
    else:
        print("No ending triggered")

if __name__ == "__main__":
    test_economy_system()
    test_ending_system()
    print("\n✅ All tests passed!")
