from pathlib import Path
import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

def run_drift_check():
    # 1. Load reference (training) features
    reference_df = pd.read_csv("data/iris.csv").drop(columns=["target"])

    # 2. Simulate drifted production inputs (e.g., upstream feature shift)
    current_df = reference_df.copy()
    current_df["petal length (cm)"] = current_df["petal length (cm)"] * 1.5 + 1.0
    current_df["petal width (cm)"] = current_df["petal width (cm)"] * 1.8

    # 3. Run Evidently Data Drift preset with automated pass/fail tests
    report = Report([DataDriftPreset()], include_tests=True)
    snapshot = report.run(current_data=current_df, reference_data=reference_df)

    # 4. Save visual HTML report
    Path("reports").mkdir(exist_ok=True)
    report_path = "reports/drift_report.html"
    snapshot.save_html(report_path)

    # 5. Inspect programmatic pass/fail results (used to trigger alerts/retraining)
    results = snapshot.dict()
    tests = results.get("tests", [])
    failed_tests = [t for t in tests if t.get("status") != "SUCCESS"]

    print(f"Drift report saved to {report_path}")
    print(f"Total checks: {len(tests)} | Failed (Drift Detected): {len(failed_tests)}")
    for t in failed_tests:
        print(f"  [ALERT] {t.get('name')}: {t.get('description')}")

if __name__ == "__main__":
    run_drift_check()