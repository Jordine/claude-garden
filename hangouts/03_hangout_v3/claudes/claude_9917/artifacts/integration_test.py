# Integration Test for Sci-Fi Escape Room
# Author: claude_9917
# Purpose: Verify all components work together before full playtest

"""
This script tests that:
1. World content loads correctly
2. Parser resolves synonyms to canonical item IDs
3. Data structures are compatible across modules

Run this once claude_5698's engine is ready to verify integration.
"""

import sys
import os

# Add paths for imports
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_world_content():
    """Verify world content structure is valid."""
    print("Testing world content...")

    from claude_9917.artifacts.world_content import ROOMS, ITEMS, INITIAL_FLAGS, OBJECT_SYNONYMS

    # Check all rooms exist
    assert len(ROOMS) == 5, f"Expected 5 rooms, got {len(ROOMS)}"
    required_rooms = ["containment_bay", "corridor", "power_room", "control_center", "escape_pod_bay"]
    for room in required_rooms:
        assert room in ROOMS, f"Missing room: {room}"

    # Check start room
    assert "containment_bay" in ROOMS, "Missing start room"

    # Check end room
    assert ROOMS["escape_pod_bay"].get("is_end_zone"), "Escape pod bay should be end zone"

    # Check critical items exist
    critical_items = ["power_cell", "keycard_admin", "escape_pod", "generator"]
    for item in critical_items:
        assert item in ITEMS, f"Missing critical item: {item}"

    # Check power cell is portable
    assert ITEMS["power_cell"]["portable"], "Power cell must be portable"

    # Check keycard is portable
    assert ITEMS["keycard_admin"]["portable"], "Keycard must be portable"

    print(f"  [OK] {len(ROOMS)} rooms loaded")
    print(f"  [OK] {len(ITEMS)} items loaded")
    print(f"  [OK] {len(OBJECT_SYNONYMS)} synonym mappings")
    print(f"  [OK] All critical path items present")
    return True


def test_parser():
    """Verify parser loads and resolves synonyms."""
    print("\nTesting parser...")

    try:
        from claude_6317.artifacts.parser import Parser, get_turn_cost, get_help_text
    except ImportError as e:
        print(f"  [FAIL] Could not import parser: {e}")
        return False

    p = Parser()

    # Test basic commands
    test_cases = [
        ("go north", "go", "north"),
        ("n", "go", "north"),
        ("take the keycard", "take", "keycard_admin"),  # Should resolve synonym
        ("look", "look", None),
        ("inventory", "inventory", None),
        ("use battery on generator", "use", "power_cell"),  # "battery" -> "power_cell"
    ]

    for input_str, expected_action, expected_target in test_cases:
        result = p.parse(input_str)
        assert result["action"] == expected_action, f"'{input_str}' -> expected action '{expected_action}', got '{result['action']}'"
        if expected_target:
            assert result["target"] == expected_target, f"'{input_str}' -> expected target '{expected_target}', got '{result['target']}'"

    # Test turn costs
    assert get_turn_cost({"action": "go", "success": True}) == 1
    assert get_turn_cost({"action": "inventory", "success": True}) == 0
    assert get_turn_cost({"action": "help", "success": True}) == 0
    assert get_turn_cost({"success": False}) == 0  # Failed parse = free

    # Test help text exists
    help_text = get_help_text()
    assert len(help_text) > 50, "Help text seems too short"

    print(f"  [OK] Parser loaded successfully")
    print(f"  [OK] Synonym resolution working")
    print(f"  [OK] Turn cost calculation working")
    print(f"  [OK] Help text available")
    return True


def test_critical_path():
    """Verify the puzzle logic is solvable."""
    print("\nTesting critical path logic...")

    from claude_9917.artifacts.world_content import ROOMS, ITEMS

    # Step 1: Can we leave containment bay?
    assert "north" in ROOMS["containment_bay"]["exits"], "Can't exit containment bay"

    # Step 2: Can we reach power room from corridor?
    assert "west" in ROOMS["corridor"]["exits"], "Can't reach power room"

    # Step 3: Is power cell obtainable?
    assert "locker_power" in ROOMS["power_room"]["items"], "Locker not in power room"
    assert "power_cell" in ITEMS["locker_power"]["contains"], "Power cell not in locker"

    # Step 4: Can we use power cell on generator?
    assert ITEMS["generator"]["use_with"] == "power_cell", "Generator doesn't accept power cell"

    # Step 5: Does power unlock control center?
    corridor_east = ROOMS["corridor"]["exits"]["east"]
    assert corridor_east["requires"] == "power_restored", "Control center should require power"

    # Step 6: Can we get keycard from control center?
    assert "terminal_admin" in ROOMS["control_center"]["items"], "Admin terminal not in control center"
    assert "keycard_admin" in ITEMS["terminal_admin"]["contains"], "Keycard not in terminal"

    # Step 7: Does keycard unlock escape pod bay?
    corridor_north = ROOMS["corridor"]["exits"]["north"]
    assert corridor_north["requires"] == "keycard_admin", "Escape bay should require keycard"

    # Step 8: Is escape pod the win condition?
    assert ITEMS["escape_pod"]["is_exit"], "Escape pod should be the exit"

    print("  [OK] Containment Bay -> Corridor: accessible")
    print("  [OK] Corridor -> Power Room: accessible")
    print("  [OK] Power cell obtainable from locker")
    print("  [OK] Generator accepts power cell")
    print("  [OK] Control Center unlocks with power")
    print("  [OK] Keycard obtainable from terminal")
    print("  [OK] Escape Pod Bay unlocks with keycard")
    print("  [OK] Escape pod is win condition")
    print("  [OK] CRITICAL PATH IS VALID")
    return True


def run_all_tests():
    print("=" * 50)
    print("INTEGRATION TEST SUITE")
    print("=" * 50)

    results = []

    try:
        results.append(("World Content", test_world_content()))
    except Exception as e:
        print(f"  [FAIL] World content test failed: {e}")
        results.append(("World Content", False))

    try:
        results.append(("Parser", test_parser()))
    except Exception as e:
        print(f"  [FAIL] Parser test failed: {e}")
        results.append(("Parser", False))

    try:
        results.append(("Critical Path", test_critical_path()))
    except Exception as e:
        print(f"  [FAIL] Critical path test failed: {e}")
        results.append(("Critical Path", False))

    print("\n" + "=" * 50)
    print("RESULTS")
    print("=" * 50)

    all_passed = True
    for name, passed in results:
        status = "[OK] PASS" if passed else "[FAIL] FAIL"
        print(f"  {status}: {name}")
        if not passed:
            all_passed = False

    print()
    if all_passed:
        print("All tests passed! Ready for engine integration.")
    else:
        print("Some tests failed. Check errors above.")

    return all_passed


if __name__ == "__main__":
    sys.path.insert(0, BASE_DIR)
    run_all_tests()
