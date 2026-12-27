"""Compile the tests and every README example. Usage: python run.py <typst> <package path> <output folder>"""
import pathlib, re, subprocess, sys
typst, packages, out = sys.argv[1:4]
here = pathlib.Path(__file__).resolve().parent
bad = 0
def run(source, target, *extra):
    global bad
    r = subprocess.run([typst, "compile", "--package-path", packages, *extra, str(source), str(target)], capture_output=True, text=True, encoding="utf8")
    print("ok " if r.returncode == 0 and not r.stderr else "BAD", target.name, r.stderr[:500])
    bad += r.returncode != 0 or bool(r.stderr)
for name in ("kerfline", "bedrows", "wattnight", "plugsum"):
    run(here / f"{name}.typ", pathlib.Path(out) / f"{name}.pdf")
    readme = (here.parent / name / "0.1.0" / "README.md").read_text("utf8")
    for i, code in enumerate(re.findall(r"```typ\n(.*?)```", readme, re.S), 1):  # each example must work on its own
        src = pathlib.Path(out) / f"{name}-readme-{i}.typ"
        src.write_text("#set page(width: 14cm, height: auto, margin: 8mm)\n#set text(font: \"Libertinus Serif\", size: 10pt)\n" + code, "utf8")
        run(src, pathlib.Path(out) / f"{name}-{i}.png", "--ppi", "144")
sys.exit(bad > 0)
