import os

print("Running Data Generator...")
os.system("python src/data_generator.py")

print("\nRunning Analysis...")
os.system("python src/analysis.py")

print("\nGenerating Visualizations...")
os.system("python src/visualization.py")

print("\nProject Completed Successfully!")
