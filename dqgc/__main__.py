from dqgc.io import load_csv
from dqgc.checks_missing import MissingValuesCheck
from dqgc.reporting import render_html_report
from dqgc.checks_duplicates import DuplicateRowsCheck
from dqgc.checks_dates import DateParseCheck



def main():
    df = load_csv("examples/sample.csv")

    checks = [
        MissingValuesCheck(),
        DuplicateRowsCheck(subset=["id"]),
        DateParseCheck(column="signup_date", fmt="%Y-%m-%d"),
    ]

    findings = []
    for check in checks:
        findings.extend(check.run(df))

    print("Findings:")
    for f in findings:
        print(f"- [{f.severity}] {f.title}")

    out = render_html_report(
        findings=findings,
        template_path="reports/report_template.html",
        out_path="reports/report.html",
    )
    print(f"\nHTML report written to: {out}")


if __name__ == "__main__":
    main()
