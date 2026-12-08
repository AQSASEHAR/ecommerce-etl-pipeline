import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.main import main


def measure_pipeline(data_folder):
    print(f"\nTesting dataset: {data_folder}")

    start_time = time.perf_counter()

    main(data_folder)

    end_time = time.perf_counter()

    elapsed_time = end_time - start_time

    print(f"Dataset: {data_folder}")
    print(f"Execution time: {elapsed_time:.2f} seconds")

    return elapsed_time


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent

    print("========== ETL PERFORMANCE TEST ==========")

    raw_time = measure_pipeline("raw")
    generated_time = measure_pipeline("generated")

    print("\n========== PERFORMANCE COMPARISON ==========")
    print(f"Raw dataset: {raw_time:.2f} seconds")
    print(f"Generated dataset: {generated_time:.2f} seconds")
