"""Run the game's automated checks in headless Chrome or Edge.

Each file in tests/*.js is a list of ok("name", condition, info) checks that
run against index.html with the animation loop stopped, so the tests call
update() and draw() by hand. No Node or npm needed, just Chrome or Edge.

Usage:
  python tests/run_tests.py                 # print results
  python tests/run_tests.py --csv out.csv   # also write milestone,check,result rows
"""
import csv, html, os, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
BROWSERS = [
    os.environ.get("CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]

HARNESS = """
<pre id="out"></pre>
<script>
const R=[]; function ok(name,cond,info){R.push((cond?"PASS ":"FAIL ")+name+(cond?"":"  -> "+info));}
function key(type,code){window.dispatchEvent(new KeyboardEvent(type,{code:code,bubbles:true,cancelable:true}));}
function step(sec,n){n=n||1;for(let i=0;i<n;i++)update(sec);}
try{
%s
}catch(e){R.push("ERROR "+e.message+String.fromCharCode(10)+e.stack);}
document.getElementById("out").textContent=R.join(String.fromCharCode(10));
</script>
"""

def find_browser():
    for b in BROWSERS:
        if b and pathlib.Path(b).exists():
            return b
    sys.exit("No Chrome/Edge found. Set the CHROME environment variable to its path.")

def run_spec(browser, spec, workdir):
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    # stop the real animation loop so the tests drive update()/draw() by hand
    page = page.replace("<script>", "<script>window.requestAnimationFrame=function(){};</script>\n<script>", 1)
    page = page.replace("</body>", HARNESS % spec.read_text(encoding="utf-8") + "</body>")
    f = workdir / (spec.stem + ".html")
    f.write_text(page, encoding="utf-8")
    r = subprocess.run([browser, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                        "--virtual-time-budget=3000", "--dump-dom", f.as_uri()],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
    m = re.search(r'<pre id="out">(.*?)</pre>', r.stdout, re.S)
    if not m:
        return ["ERROR no output from the browser"]
    return [l for l in html.unescape(m.group(1)).splitlines() if l.strip()]

def main():
    csv_path = sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else None
    browser = find_browser()
    rows, failed = [], 0
    with tempfile.TemporaryDirectory() as tmp:
        for spec in sorted(TESTS.glob("*.js")):
            for line in run_spec(browser, spec, pathlib.Path(tmp)):
                status, _, name = line.partition(" ")
                if status not in ("PASS", "FAIL"):
                    status, name = "FAIL", line
                name = name.split("  ->")[0]
                rows.append((spec.stem, name, status))
                if status == "FAIL":
                    failed += 1
                print(f"{spec.stem:5} {status} {name}")
    print(f"\n{len(rows) - failed} passed, {failed} failed")
    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(["milestone", "check", "result"]); w.writerows(rows)
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
