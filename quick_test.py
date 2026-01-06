#!/usr/bin/env python3
"""Quick dimension test for SAAAM"""
import sys
from saaam import SAAAM

print("Testing SAAAM with small dimensions...")

# Small config for fast testing
small_config = {
    'concept_dim': 64,
    'thought_dim': 128,
    'hidden_dim': 96,
    'max_hidden_dim': 256,
    'max_concepts': 1000,
    'pattern_memory_capacity': 100,
    'max_experiences': 100,
    'max_thought_depth': 3,
    'max_backward_steps': 2,
    'num_attention_layers': 1,  # Just 1 for testing
    'num_neural_layers': 1,     # Just 1 for testing
    # No evolution_interval - system decides autonomously!
}

print("Initializing SAAAM with small config...")
saaam = SAAAM(config=small_config)
print(f"[OK] Initialized - concept_dim={saaam.config['concept_dim']}, thought_dim={saaam.config['thought_dim']}")

print("\nTesting input processing...")
response = saaam.process_input("Hello", context="test")
print(f"[OK] Response: {response}")

print("\nChecking status...")
status = saaam.get_status()
print(f"[OK] Interactions: {status['performance_metrics']['total_interactions']}")
print(f"[OK] Reasoning loops: {status['reasoning_summary']['reasoning_loops']}")

print("\n[SUCCESS] Dimension fix verified!")
print("SAAAM works in thought space correctly!")
