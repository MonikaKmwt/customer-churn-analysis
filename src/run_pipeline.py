# This script runs the entire customer churn analysis pipeline by executing the individual scripts in sequence.

import os

os.system('python src/data_cleaning.py')
os.system('python src/feature_engineering.py')
os.system('python src/customer_segment.py')
os.system('python src/churn_analysis.py')
os.system('python src/churn_model.py')


'''

import subprocess


def run_script(script_name):
    print(f"\nRunning {script_name}...")

    result = subprocess.run(
        ["python", f"src/{script_name}"],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.returncode != 0:
        print(result.stderr)
        raise Exception(f"{script_name} failed!")

    print(f"{script_name} completed successfully.")


def main():

    print("Starting Customer Churn Analysis Pipeline")

    run_script("data_cleaning.py")
    run_script("feature_engineering.py")
    run_script("churn_analysis.py")
    run_script("churn_model.py")

    print("\nPipeline finished successfully!")


if __name__ == "__main__":
    main()

'''
