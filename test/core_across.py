#!/usr/bin/env python3
"""A position across a being's lines (the system `across`), and a place of one being shown at a place of another (the verb
`depict`), in a garden of the core (core 4.19).

Builds what it needs, as test/core_measure.py does: a release of the core made from this tree (v1.0.0), and a GARDEN grown
from it, holding no row of its own: a storey lending three lines, the plan that shows it calibrated by two corners, the
building's model in whose world four points of the storey are placed, and a camera mounted on the storey with a zone and a
cable's run beside it.

law: `across` beside `along` in the standards' systems, and `depict` among the verbs' rows, the law holding together. gate:
the beans saved through the core's gate; each wrong form refused by the rule that reads it, by name; an `along` position
read as before; a garden that keeps either row in its own law told to take it out.

Run: python3 test/core_across.py   (0 = green; about half a minute)
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'bin'))
from core import read  # noqa: E402
import grow  # noqa: E402 — a release of the core, and a garden grown from it

FAILS = []
PY = sys.executable
VERSION = str(read.data(os.path.join(ROOT, 'core', 'law', 'core.yaml'))['version'])


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[:1500]))
    if not cond:
        FAILS.append(name)


class R:
    def __init__(self, p):
        self.returncode, self.out = p.returncode, p.stdout + p.stderr


def run(*a, cwd=None):
    e = dict(os.environ, GIT_AUTHOR_NAME='sam', GIT_AUTHOR_EMAIL='sam@x', GIT_COMMITTER_NAME='sam',
             GIT_COMMITTER_EMAIL='sam@x', PYTHONIOENCODING='utf-8')
    return R(subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd or G, env=e))


def text(path, root=None):
    with open(os.path.join(root or G, path), encoding='utf-8') as fh:
        return fh.read()


def write(path, t, root=None):
    p = os.path.join(root or G, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)


def clean():
    return run('git', 'status', '--porcelain').out.strip() == ''


def refused(path, old, new, rule, says):
    """The gate's verdict on the bean at `path` with `old` written as `new`: (refused by `rule` saying `says`, output);
    the bean put back."""
    keep = text(path)
    assert old in keep, old
    write(path, keep.replace(old, new, 1))
    r = run(PY, 'bin/check.py')
    write(path, keep)
    return r.returncode != 0 and any(ln.startswith(rule) and says in ln for ln in r.out.split('\n')), r.out[-900:]


T = tempfile.mkdtemp(prefix='core-across-')
REL, G = os.path.join(T, 'release'), os.path.join(T, 'garden')

STOREY = """---
bean: storey-a
kind: site
title: "storey-a — the first storey of a building"
summary: "A storey lending three lines: two along its inner walls from their corner, and up from its finished floor."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
details:
  lines:
    line-a: { from: "the inner corner of the walls at the plan's bottom left", runs: "along the bottom wall, toward the right", ends_m: 11.04 }
    line-b: { from: "the inner corner of the walls at the plan's bottom left", runs: "along the left wall, toward the top", ends_m: 26.8 }
    up: { from: "its finished floor level", runs: "upward, square to the floor" }
---
The storey.
"""

PLAN = """---
bean: plan-a
kind: document
title: "plan-a — the storey's plan, one page"
summary: "The storey's plan, calibrated by two corners."
statements:
  - read:   { by: sam, at: now }
  - own:    { by: sam, of: self }
  - about:  { of: [storey-a] }
  - depict: { id: corner-a, by: self, of: "storey-a/line-a,line-b+0,0", at: "plan-a/page-bottom,page-left+0.081036,0.049864" }
  - depict: { id: corner-b, by: self, of: "storey-a/line-a,line-b+11.04,26.8", at: "plan-a/page-bottom,page-left+0.214312,0.379256" }
details:
  lines:
    page-bottom: { from: "the page's bottom-left corner", runs: "along its bottom edge, toward its right", ends_m: 0.297 }
    page-left: { from: "the page's bottom-left corner", runs: "along its left edge, toward its top", ends_m: 0.42 }
---
The plan.
"""

MODEL = """---
bean: model-a
kind: document
title: "model-a — the building's model, its world in metres"
summary: "The building's model, in whose world the storey is placed by four points."
statements:
  - read:   { by: sam, at: now }
  - own:    { by: sam, of: self }
  - about:  { of: [storey-a] }
  - depict: { id: origin, by: self, of: "storey-a/line-a,line-b,up+0,0,0", at: "model-a/x,y,z+10,20,12.6" }
  - depict: { id: along-a, by: self, of: "storey-a/line-a,line-b,up+1,0,0", at: "model-a/x,y,z+11,20,12.6" }
  - depict: { id: along-b, by: self, of: "storey-a/line-a,line-b,up+0,1,0", at: "model-a/x,y,z+10,21,12.6" }
  - depict: { id: along-up, by: self, of: "storey-a/line-a,line-b,up+0,0,1", at: "model-a/x,y,z+10,20,13.6" }
details:
  lines:
    x: { from: "the model's origin", runs: "along its x axis" }
    y: { from: "the model's origin", runs: "along its y axis" }
    z: { from: "the model's origin", runs: "along its z axis, upward" }
---
The model.
"""

CAMERA = """---
bean: cam-1
kind: component
title: "cam-1 — a camera on the storey's left wall"
summary: "A camera mounted 2.6 m up, the room it is in an area of the storey, its cable's run a path."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - be:   { id: mount, by: self, at: "storey-a/line-a,line-b,up+0.2,4.1,2.6", as: location }
  - be:   { id: room, by: self, at: "storey-a/line-a,line-b+0,0..5.5,8", as: location }
  - be:   { id: run, by: self, at: "storey-a/line-a,line-b+0.2,4.1;0.2,-0.01;3,-0.01", as: location }
---
The camera.
"""

CORE = """---
bean: core-b
kind: document
title: "core-b — a drill core"
summary: "A core whose depth is one line."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - be:   { id: sample, by: self, at: "core-b/depth+1.2", as: location }
details:
  lines:
    depth: { from: "the core's top", runs: "down the core" }
---
The core.
"""

OWN_ROWS = """---
namespaces: []
verbs:
  - verb: depict
    meaning: "to show, at a place of one's own, a place of another being"
    roles: { by: { shape: being }, of: { shape: position }, at: { shape: position } }
    required: [by, of, at]
systems:
  - system: across
    dimension: place
    complement: [stated, bearer]
    neighbours: metered
    meaning: "a position across lines a being lends"
    pattern: "^[a-z0-9-]+/[a-z0-9-]+(,[a-z0-9-]+)+\\\\+.+$"
    form_note: "`<being>/<line>,<line>+<m>,<m>`"
    example: "storey-a/line-a,line-b+3.19,2.79"
    establishes: "false"
    why: "a position across a being's lines says where on it, never which being is there"
---
# garden — the garden's own rows
"""

try:
    # ---- THE RELEASE: v1.0.0, a release of the core made from this tree, and a garden grown from it
    grow.release(REL)
    r = grow.garden(REL, G, 'sam')
    check(f"a garden grows from v1.0.0 in the core (core@{VERSION})",
          r.returncode == 0 and f'core@{VERSION}' in text('GARDEN.md'), r.out[-800:])
    run(PY, 'bin/install.py')

    # ---- THE LAW: across beside along, depict among the verbs' rows
    systems = {s['system']: s for s in read.data(os.path.join(ROOT, 'core', 'law', 'systems.yaml'))['systems']}
    names = list(systems)
    across, along = systems.get('across') or {}, systems.get('along') or {}
    check("law: `across` is a system of the standards, beside `along`, a place metered in length and read through the "
          "being's own lines", names.index('across') == names.index('along') + 1 and across.get('dimension') == 'place'
          and across.get('resolves_through') == 'local-frame'
          and (across.get('restrictions') or {}).get('metered') == 'length', across)
    forms = {'a point': 'storey-a/line-a,line-b+3.19,2.79', 'a point of three lines': 'storey-a/line-a,line-b,up+0.2,4.1,2.6',
             'a point behind a line\'s start': 'storey-a/line-a,line-b+-0.01,2', 'a window': 'storey-a/line-a,line-b+0,0..5.5,8',
             'a path': 'storey-a/line-a,line-b+0.2,4.1;0.2,0;3,0', 'a ring': 'storey-a/line-a,line-b+0,0;5,0;5,5;0,0'}
    got = {k: (bool(re.match(across['pattern'], v)), bool(re.match(along['pattern'], v))) for k, v in forms.items()}
    check("law: each form `across` writes is in its pattern and in none of `along`'s, one spelling one system: "
          + ', '.join(forms), all(a and not b for a, b in got.values()), got)
    one = 'core-b/depth+1.2'
    check("law: a position along one line is `along`'s and never `across`'s",
          re.match(along['pattern'], one) and not re.match(across['pattern'], one))
    verbs = {v['verb']: v for v in read.data(os.path.join(ROOT, 'core', 'law', 'verbs.yaml'))['verbs']}
    d = verbs.get('depict') or {}
    check("law: `depict` is a verb of the core, `by` a being, `of` and `at` positions, each required",
          d.get('home') == 'core' and d.get('required') == ['by', 'of', 'at']
          and {k: (v or {}).get('shape') for k, v in (d.get('roles') or {}).items()}
          == {'by': 'being', 'of': 'position', 'at': 'position'}, d)
    r = run(PY, 'core/check.py', '--law')
    check("law: the core's law holds together with `across` and `depict`", r.returncode == 0 and '0 error(s)' in r.out,
          r.out[-400:])

    # ---- THE GATE: a storey, its plan, its model and a camera, saved through the core's gate with no row of its own
    for b, t in (('storey-a', STOREY), ('plan-a', PLAN), ('model-a', MODEL), ('cam-1', CAMERA), ('core-b', CORE)):
        write(f'beans/{b}.md', t)
    r = run(PY, 'bin/save.py', 'sam', 'a storey, its plan and its model, a camera on it, and a drill core',
            '--body', '- action: wrote [[storey-a]], [[plan-a]], [[model-a]], [[cam-1]] and [[core-b]]')
    check("gate: a plan calibrated by two corners, a storey placed in a model's world by four, a camera's mount, an area "
          "and a path across the storey's lines, and a position along one line, saved through the core's gate",
          r.returncode == 0 and clean() and 'VOCAB' not in run('git', 'show', '--stat', 'HEAD').out, r.out[-1500:])
    pp, cp = 'beans/plan-a.md', 'beans/cam-1.md'
    for name, path, old, new, rule, says in (
            ("a depict with no `at`", pp, ', at: "plan-a/page-bottom,page-left+0.081036,0.049864" }', ' }',
             'valency', "`at` is required"),
            ("a depict of a text, not a position", pp, 'of: "storey-a/line-a,line-b+0,0"', 'of: "the corner of the walls"',
             'frame', "is in no system's form"),
            ("a depict at a text, not a position", pp, 'at: "plan-a/page-bottom,page-left+0.081036,0.049864"',
             'at: "the page\'s corner"', 'frame', "is in no system's form"),
            ("a depict holding a role it does not take", pp, 'id: corner-a, by: self,', 'id: corner-a, by: self, as: corner,',
             'form', "`as` is no role"),
            ("one line read across two distances", cp, 'storey-a/line-a,line-b,up+0.2,4.1,2.6', 'storey-a/line-a+0.2,4.1',
             'valency', "is in no system's form"),
            ("lines with no distance", cp, 'storey-a/line-a,line-b,up+0.2,4.1,2.6', 'storey-a/line-a,line-b,up',
             'valency', "is in no system's form"),
            ("a distance in another unit", cp, 'up+0.2,4.1,2.6', 'up+0.2ft,4.1,2.6', 'valency', "is in no system's form"),
            ("a window with one corner's distance missing", cp, '+0,0..5.5,8', '+0,0..5.5', 'valency',
             "is in no system's form")):
        ok, out = refused(path, old, new, rule, says)
        check(f"gate: {name} is refused by rule `{rule}`", ok, out)
    check("gate: the garden is as it was saved", run(PY, 'bin/check.py').returncode == 0 and clean())

    # ---- A GARDEN THAT KEEPS EITHER ROW IN ITS OWN LAW: told to take it out, one name one row
    keep = text('VOCAB.md')
    write('VOCAB.md', OWN_ROWS)
    r = run(PY, 'bin/check.py')
    write('VOCAB.md', keep)
    check("adopt: a garden whose own law holds `depict` and `across` is told each is the law's already, by name",
          r.returncode != 0 and "`depict` is declared already" in r.out
          and "`across` is a system of the standards already" in r.out, r.out[-900:])
except Exception as e:
    import traceback
    traceback.print_exc()
    FAILS.append(f"the suite raised {type(e).__name__}: {e}")
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_across: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
