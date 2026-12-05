"""Build the project report: export the data, then render it with BIRT.

Steps
  1. Run the automated game checks        -> reports/data/tests.csv
  2. Read the git history                 -> reports/data/milestones.csv
  3. Map the requirements to the checks   -> reports/data/criteria.csv
  4. Render project-report.rptdesign      -> reports/output/project-report.pdf and .html

Needs: Python 3, git, Chrome or Edge (for the checks), a JDK 21+ and the BIRT
runtime (see the "Generate the report" section in README.md).

Usage:
  python reports/build_report.py
Environment (optional):
  BIRT_HOME  folder that contains ReportEngine/ (default: ~/birt/runtime)
  JAVA_HOME  JDK 21 or newer (BIRT 4.25 will not run on Java 17)
"""
import csv, datetime, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
DATA = REPORTS / "data"
OUTPUT = REPORTS / "output"
DESIGN = REPORTS / "project-report.rptdesign"
REPO_URL = "https://github.com/kerloy/catch-the-falling-stars"

# Each acceptance criterion from requirements.md section 8, and the automated
# checks (by name) that give evidence for it. No checks listed = not tested yet.
CRITERIA = [
    ("1", "Opening index.html shows the start screen; Space starts the game",
     ["starts on start screen", "Space starts the game"]),
    ("2", "Arrow keys / A / D move the basket and it cannot leave the screen",
     ["right moves by speed*dt", "clamped at right edge", "A moves left and clamps at left edge", "D moves right"]),
    ("3", "Catching stars raises the score; catching rocks removes a life",
     ["catching a star adds points", "catching a rock loses a life"]),
    ("4", "At 0 lives the game over screen appears with the final and best score",
     ["dies -> game over", "game over screen draws"]),
    ("5", "Best score survives a page reload",
     ["best saved to localStorage", "loadBest reads it back"]),
    ("6", "The game visibly gets harder as the score increases",
     ["fall speed increases with score", "spawn interval shrinks with score",
      "more items spawn per 10s at higher score"]),
    ("7", "Changing an emoji or colour in CONFIG changes the game with no other edits", []),
]


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def export_tests():
    r = run([sys.executable, str(ROOT / "tests" / "run_tests.py"), "--csv", str(DATA / "tests.csv")])
    print(r.stdout.strip().splitlines()[-1])
    with open(DATA / "tests.csv", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def export_milestones(tests):
    counts = {}
    for t in tests:
        c = counts.setdefault(t["milestone"], [0, 0])
        c[0] += 1
        c[1] += t["result"] == "PASS"
    log = run(["git", "log", "--reverse", "--format=%h|%ad|%s", "--date=short"], cwd=ROOT).stdout.splitlines()
    rows = []
    for line in log:
        commit, date, message = line.split("|", 2)
        tags = run(["git", "tag", "--points-at", commit], cwd=ROOT).stdout.split()
        tag = tags[0] if tags else "-"
        total, passed = counts.get(tag, (None, None))
        rows.append([tag, commit, date, message, "n/a" if total is None else total, "n/a" if total is None else passed])
    write_csv(DATA / "milestones.csv", ["tag", "commit", "date", "message", "checks", "passed"], rows)
    return len(rows)


def export_criteria(tests):
    result = {t["check"]: t["result"] for t in tests}
    rows = []
    for num, text, checks in CRITERIA:
        if not checks:
            status, evidence = "Not tested yet", "Needs a manual check"
        else:
            ok = all(result.get(c) == "PASS" for c in checks)
            status = "Pass" if ok else "Fail"
            evidence = "%d automated checks" % len(checks)
        rows.append([num, text, status, evidence])
    write_csv(DATA / "criteria.csv", ["number", "criterion", "status", "evidence"], rows)


def render(params):
    birt = pathlib.Path(os.environ.get("BIRT_HOME", pathlib.Path.home() / "birt" / "runtime"))
    lib = birt / "ReportEngine" / "lib"
    if not lib.exists():
        sys.exit("BIRT runtime not found at %s. Set BIRT_HOME." % birt)
    java = pathlib.Path(os.environ["JAVA_HOME"]) / "bin" / "java" if os.environ.get("JAVA_HOME") else "java"
    OUTPUT.mkdir(exist_ok=True)
    # We call BIRT's ReportRunner class directly. The genReport.bat wrapper breaks on
    # Windows: it splits arguments at "=" and ignores everything after the 9th argument.
    for fmt, ext in (("PDF", "pdf"), ("HTML", "html")):
        target = OUTPUT / ("project-report." + ext)
        if target.exists():
            target.unlink()
        cmd = [str(java), "-cp", str(lib / "*"), "org.eclipse.birt.report.engine.api.ReportRunner",
               "-f", fmt, "-o", str(target)]
        for k, v in params.items():
            cmd += ["-p", "%s=%s" % (k, v)]
        cmd.append(str(DESIGN))
        r = run(cmd)
        text = r.stdout + r.stderr
        if "SEVERE" in text or "Exception" in text or not target.exists():
            print(text[-3000:])
            sys.exit("BIRT could not render %s" % fmt)
        print("wrote", target)


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    tests = export_tests()
    commits = export_milestones(tests)
    export_criteria(tests)
    passed = sum(t["result"] == "PASS" for t in tests)
    render({
        "DataDir": str(DATA),
        "RepoUrl": REPO_URL,
        "Generated": datetime.date.today().isoformat(),
        "Commits": commits,
        "TotalChecks": len(tests),
        "PassedChecks": passed,
    })


if __name__ == "__main__":
    main()
