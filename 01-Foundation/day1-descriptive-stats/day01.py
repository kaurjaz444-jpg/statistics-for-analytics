# Day 1: Descriptive Statistics
import numpy as np

# Create sample data
np.random.seed(42)
scores = np.random.normal(75, 15, 100).astype(int)

print("=== DESCRIPTIVE STATISTICS ===")
print(f"Mean: {np.mean(scores):.2f}")
print(f"Median: {np.median(scores):.2f}")
print(f"Standard Deviation: {np.std(scores):.2f}")
print(f"Minimum: {np.min(scores)}")
print(f"Maximum: {np.max(scores)}")

print("\n✅ Day 1 Complete! Check your GitHub Desktop.")