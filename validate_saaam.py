#!/usr/bin/env python3
"""
Quick validation script for SAAAM Intelligence System
Verifies module structure and basic initialization
"""

import sys

print("="*70)
print("SAAAM INTELLIGENCE - VALIDATION")
print("="*70 + "\n")

# Import SAAAM
try:
    import saaam as saaam_module
    print("[OK] Module loaded successfully\n")
except Exception as e:
    print(f"[ERROR] Failed to load module: {e}")
    sys.exit(1)

# Validate all core classes exist
required_classes = [
    'SacredGeometryEngine',
    'PureNeuralCore',
    'FrequencyProcessor',
    'ConceptMemoryBank',
    'AdaptiveAttention',
    'NeuroplasticLayer',
    'PatternMemory',
    'ThoughtState',
    'ExperienceManager',
    'BackwardReasoning',
    'SAAAM',
]

print("Validating core classes:")
for class_name in required_classes:
    if hasattr(saaam_module, class_name):
        print(f"  [OK] {class_name}")
    else:
        print(f"  [ERROR] Missing: {class_name}")
        sys.exit(1)

# Validate SAAAM has required methods
print("\nValidating SAAAM methods:")
SAAAM = saaam_module.SAAAM
required_methods = [
    '__init__',
    'process_input',
    'get_status',
    'save',
    'load',
    '_generate_response',
    '_update_performance_metrics',
    '_check_evolution',
    '_evolve_system',
]

for method_name in required_methods:
    if hasattr(SAAAM, method_name):
        print(f"  [OK] {method_name}")
    else:
        print(f"  [ERROR] Missing: {method_name}")
        sys.exit(1)

# Quick instantiation test
print("\nTesting SacredGeometryEngine instantiation...")
try:
    geometry = saaam_module.SacredGeometryEngine()
    print(f"  [OK] SacredGeometryEngine created")
    print(f"    - Alpha freq: {geometry.alpha_freq} Hz")
    print(f"    - Beta freq: {geometry.beta_freq} Hz")
    print(f"    - Gamma freq: {geometry.gamma_freq} Hz")
    print(f"    - Golden ratio: {geometry.phi:.6f}")
    print(f"    - Fibonacci(7): {geometry.fibonacci(7)}")
except Exception as e:
    print(f"  [ERROR] {e}")
    sys.exit(1)

print("\n" + "="*70)
print("ALL VALIDATIONS PASSED [OK]")
print("SAAAM Intelligence System structure is complete!")
print("="*70 + "\n")
print("Note: Full system initialization takes time due to neural network")
print("      creation. Run new_model-error-correcting.py directly for")
print("      interactive mode.")
print()
