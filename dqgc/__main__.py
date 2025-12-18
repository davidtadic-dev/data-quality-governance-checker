from dqgc.io import load_csv
from dqgc.checks_missing import MissingValuesCheck


def main():
    df = load_csv("examples/sample.csv")

    checks = [
        MissingValuesCheck(),
    ]

    findings = []
    for check in checks:
        findings.extend(check.run(df))

    print("Findings:")
    for f in findings:
        print(f"- [{f.severity}] {f.title}")


if __name__ == "__main__":
    main()
