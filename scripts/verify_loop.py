import subprocess
import sys
from pathlib import Path

MAX_LOOPS = 3
MAX_LOG_CHARS = 3000


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
    combined = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
    if len(combined) > MAX_LOG_CHARS:
        combined = combined[-MAX_LOG_CHARS:]
    return proc.returncode, combined


def write_failure_report(step: str, attempt: int, log_text: str) -> Path:
    report_path = Path("scripts/.last_verify_error.log")
    report_path.write_text(
        f"Attempt: {attempt}/{MAX_LOOPS}\nFailed step: {step}\n\n{log_text}\n",
        encoding="utf-8",
    )
    return report_path


def main() -> None:
    for attempt in range(1, MAX_LOOPS + 1):
        print(f"=== Verify Attempt {attempt}/{MAX_LOOPS} ===")

        lint_code, lint_out = run_cmd(["ruff", "check", "."])
        if lint_code != 0:
            report = write_failure_report("ruff check .", attempt, lint_out)
            print(f"[FAIL] ruff check . -> saved log to {report}")
            print(lint_out)
            continue

        test_code, test_out = run_cmd(["pytest"])
        if test_code != 0:
            report = write_failure_report("pytest", attempt, test_out)
            print(f"[FAIL] pytest -> saved log to {report}")
            print(test_out)
            continue

        print("[PASS] ruff check . and pytest both passed.")
        sys.exit(0)

    print(f"[STOP] Failed after {MAX_LOOPS} attempts. Check scripts/.last_verify_error.log")
    sys.exit(1)


if __name__ == "__main__":
    main()
