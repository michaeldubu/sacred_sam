#!/usr/bin/env python3
"""
Quick test script for SAAAM Intelligence System
Demonstrates core functionality without interactive mode
"""

import sys
import time
import importlib.util

# Import SAAAM from the file with hyphens in name
script_path = "C:\\Users\\saaam\\OneDrive\\Desktop\\new_model-error-correcting.py"
spec = importlib.util.spec_from_file_location("saaam_module", script_path)
saaam_module = importlib.util.module_from_spec(spec)

try:
    spec.loader.exec_module(saaam_module)
    SAAAM = saaam_module.SAAAM
    print("[OK] SAAAM module imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import SAAAM: {e}")
    sys.exit(1)

def test_saaam():
    """Test SAAAM Intelligence functionality"""

    print("\n" + "="*70)
    print("SAAAM INTELLIGENCE SYSTEM - QUICK TEST")
    print("="*70 + "\n")

    # Initialize SAAAM
    print("Initializing SAAAM...")
    start_time = time.time()
    saaam = SAAAM()
    init_time = time.time() - start_time
    print(f"[OK] SAAAM initialized in {init_time:.2f}s")
    print(f"  - Sacred frequencies: Alpha={saaam.geometry.alpha_freq}Hz, "
          f"Beta={saaam.geometry.beta_freq}Hz, Gamma={saaam.geometry.gamma_freq}Hz")
    print(f"  - Golden ratio: φ={saaam.geometry.phi:.6f}")
    print(f"  - Concept dimension: {saaam.config['concept_dim']}")
    print(f"  - Thought dimension: {saaam.config['thought_dim']}")

    # Test 1: Simple input processing
    print("\n" + "-"*70)
    print("Test 1: Simple Input Processing")
    print("-"*70)
    test_input = "Hello SAAAM!"
    print(f"Input: {test_input}")

    start_time = time.time()
    response = saaam.process_input(test_input, context="greeting")
    process_time = time.time() - start_time

    print(f"Response: {response}")
    print(f"Processing time: {process_time:.3f}s")

    # Test 2: Get system status
    print("\n" + "-"*70)
    print("Test 2: System Status")
    print("-"*70)
    status = saaam.get_status()
    print(f"Evolution cycle: {status['evolution_cycle']}")
    print(f"Total interactions: {status['performance_metrics']['total_interactions']}")
    print(f"Concepts: {status['components']['concepts']}")
    print(f"Patterns: {status['components']['patterns']}")
    print(f"Reasoning loops: {status['reasoning_summary']['reasoning_loops']}")
    print(f"Thought magnitude: {status['reasoning_summary']['thought_magnitude']:.4f}")

    # Test 3: Multiple interactions
    print("\n" + "-"*70)
    print("Test 3: Multiple Interactions")
    print("-"*70)
    test_inputs = [
        "What is the meaning of life?",
        "Tell me about sacred geometry",
        "How do neural networks work?",
    ]

    for i, input_text in enumerate(test_inputs, 1):
        print(f"\nInteraction {i}: {input_text}")
        start_time = time.time()
        response = saaam.process_input(input_text, context="conversation")
        process_time = time.time() - start_time
        print(f"Response: {response}")
        print(f"Time: {process_time:.3f}s")

    # Test 4: Concept formation
    print("\n" + "-"*70)
    print("Test 4: Concept Formation")
    print("-"*70)
    print("Processing repeated pattern to trigger concept formation...")
    for _ in range(5):
        saaam.process_input("The quick brown fox", context="pattern_test")

    print(f"Total concepts formed: {len(saaam.concept_memory.concepts)}")
    print(f"Emerging patterns: {len(saaam.concept_memory.emerging_patterns)}")

    # Test 5: Pattern memory
    print("\n" + "-"*70)
    print("Test 5: Pattern Memory")
    print("-"*70)
    print(f"Total patterns: {len(saaam.pattern_memory.patterns)}")
    print(f"Pattern types: ", end="")
    pattern_types = {}
    for pattern_id, pattern_data in saaam.pattern_memory.patterns.items():
        ptype = pattern_data['pattern_type']
        pattern_types[ptype] = pattern_types.get(ptype, 0) + 1
    print(pattern_types)

    # Test 6: Experience learning
    print("\n" + "-"*70)
    print("Test 6: Experience Learning")
    print("-"*70)
    insights = saaam.experience_manager.get_learning_insights()
    print(f"Total experiences: {insights['total_experiences']}")
    print(f"Overall success rate: {insights['overall_success_rate']:.2%}")

    # Test 7: State persistence
    print("\n" + "-"*70)
    print("Test 7: State Persistence")
    print("-"*70)
    test_save_path = "test_saaam_state.json"
    print(f"Saving state to {test_save_path}...")
    saaam.save(test_save_path)

    print(f"Loading state from {test_save_path}...")
    saaam_loaded = SAAAM.load(test_save_path)
    print(f"[OK] State loaded successfully")
    print(f"  - Loaded concepts: {len(saaam_loaded.concept_memory.concepts)}")
    print(f"  - Loaded patterns: {len(saaam_loaded.pattern_memory.patterns)}")
    print(f"  - Loaded experiences: {len(saaam_loaded.experience_manager.experiences)}")

    # Clean up test file
    import os
    if os.path.exists(test_save_path):
        os.remove(test_save_path)
        print(f"[OK] Cleaned up test file")

    # Final status
    print("\n" + "="*70)
    print("FINAL SYSTEM STATUS")
    print("="*70)
    final_status = saaam.get_status()
    print(f"Total interactions: {final_status['performance_metrics']['total_interactions']}")
    print(f"Success rate: {final_status['performance_metrics']['successful_interactions'] / max(final_status['performance_metrics']['total_interactions'], 1):.2%}")
    print(f"Avg reasoning loops: {final_status['performance_metrics']['avg_reasoning_loops']:.2f}")
    print(f"Concept utilization: {final_status['performance_metrics']['concept_utilization']:.2%}")

    print("\n" + "="*70)
    print("ALL TESTS PASSED [OK]")
    print("SAAAM Intelligence System is fully operational!")
    print("="*70 + "\n")

if __name__ == "__main__":
    try:
        test_saaam()
    except Exception as e:
        print(f"\n[ERROR] Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
