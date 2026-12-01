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
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from decimal import Decimal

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
        self.returncode, self.out, self.stdout = p.returncode, p.stdout + p.stderr, p.stdout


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

MODEL_B = """---
bean: model-b
kind: document
title: "model-b — the building's model, turned a quarter"
summary: "A model whose x runs against the storey's line-b and whose y along its line-a."
statements:
  - read:   { by: sam, at: now }
  - own:    { by: sam, of: self }
  - about:  { of: [storey-a] }
  - depict: { id: origin, by: self, of: "storey-a/line-a,line-b,up+0,0,0", at: "model-b/x,y,z+10,20,12.6" }
  - depict: { id: along-a, by: self, of: "storey-a/line-a,line-b,up+1,0,0", at: "model-b/x,y,z+10,21,12.6" }
  - depict: { id: along-b, by: self, of: "storey-a/line-a,line-b,up+0,1,0", at: "model-b/x,y,z+9,20,12.6" }
  - depict: { id: along-up, by: self, of: "storey-a/line-a,line-b,up+0,0,1", at: "model-b/x,y,z+10,20,13.6" }
details:
  lines:
    x: { from: "the model's origin", runs: "along its x axis" }
    y: { from: "the model's origin", runs: "along its y axis" }
    z: { from: "the model's origin", runs: "along its z axis, upward" }
---
The turned model.
"""

LOOKS = """  - read: { by: sam, at: now }
  - look: { id: view, by: self, from: "storey-a/line-a,line-b,up+0.2,4.1,2.6", to: "storey-a/line-a,line-b,up+3.2,8.1,0" }
  - look: { id: tilted, by: self, from: "storey-a/line-a,line-b,up+0.2,4.1,2.6", to: "storey-a/line-a,line-b,up+3.2,8.1,0", up: "storey-a/line-a,line-b,up+0.2,5.1,3.6" }
  - look: { id: room-view, by: self, from: "storey-a/line-a,line-b+0,0..5.5,8", to: "storey-a/line-a,line-b,up+3.2,8.1,0" }
"""

VIEW_VOCAB = """---
namespaces: []
verbs:
  - verb: look
    meaning: "to look from a place toward another: a being (`by`) looks from its eye (`from`) toward a point (`to`), the top of its view toward `up` where said, else along the `up` line of the being its eye is across"
    roles: { by: { shape: being }, from: { shape: position }, to: { shape: position } }
    qualifiers: { up: { shape: position } }
    required: [by, from, to]
crosswalks:
  - crosswalk: test-viewpoint
    system: bcf
    series: "3.0"
    model: viewpoint
    statements: { verb: look }
    format: json
    act: { verb: read }
    keep: bean
    fields:
      camera: { from: bean }
      id: { from: id }
      "perspective_camera.camera_view_point": { from: from, as: world }
      "perspective_camera.camera_direction": { from: [from, to], as: direction }
      "perspective_camera.camera_up_vector": { from: [from, up], as: { direction: up } }
    meaning: "a viewpoint's perspective camera, as BCF 3.0's API writes it: its eye, its direction and its up, in the model's world"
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

    # ---- A FRAME: a being's lines placed in a world by its depicts, every point exact (core/crosswalk.py Frame)
    from fractions import Fraction
    from core.crosswalk import Frame, Carry, across_point, decimal_of
    D = Decimal
    unit = [("storey-a/line-a,line-b,up+0,0,0", "model-a/x,y,z+10,20,12.6"),
            ("storey-a/line-a,line-b,up+1,0,0", "model-a/x,y,z+11,20,12.6"),
            ("storey-a/line-a,line-b,up+0,1,0", "model-a/x,y,z+10,21,12.6"),
            ("storey-a/line-a,line-b,up+0,0,1", "model-a/x,y,z+10,20,13.6")]
    turned = [(o, a.replace('model-a', 'model-b')) for o, a in (
        ("storey-a/line-a,line-b,up+0,0,0", "model-a/x,y,z+10,20,12.6"),
        ("storey-a/line-a,line-b,up+1,0,0", "model-a/x,y,z+10,21,12.6"),
        ("storey-a/line-a,line-b,up+0,1,0", "model-a/x,y,z+9,20,12.6"),
        ("storey-a/line-a,line-b,up+0,0,1", "model-a/x,y,z+10,20,13.6"))]
    fu, _ = Frame.of('storey-a', unit)
    ft, _ = Frame.of('storey-a', turned)
    eye, target = 'storey-a/line-a,line-b,up+0.2,4.1,2.6', 'storey-a/line-a,line-b,up+3.2,8.1,0'
    check("frame: four points place a storey's three lines in a model's world, a point carried exactly as a sum of "
          "products of the numbers written",
          fu.world_of(eye) == ({'x': D('10.2'), 'y': D('24.1'), 'z': D('15.2')}, None)
          and ft.world_of(eye) == ({'x': D('5.9'), 'y': D('20.2'), 'z': D('15.2')}, None),
          (fu.world_of(eye), ft.world_of(eye)))
    check("frame: a point of the plan's two lines lies on the storey's floor, at nought along `up`",
          ft.world_of('storey-a/line-a,line-b+3,4')[0] == {'x': D('6'), 'y': D('23'), 'z': D('12.6')},
          ft.world_of('storey-a/line-a,line-b+3,4'))
    check("frame: the direction is the target less the eye, exactly, never made a unit's length (BCF's readers do that)",
          ft.direction(eye, target) == ({'x': D('-4'), 'y': D('3'), 'z': D('-2.6')}, None), ft.direction(eye, target))
    check("frame: a line's own direction in the world, one metre along it", ft.along('up') == ({'x': D('0'), 'y': D('0'),
                                                                                                'z': D('1')}, None))
    check("frame: a point of the world read back onto the storey's lines through the frame's inverse, exactly",
          ft.onto({'x': D('5.9'), 'y': D('20.2'), 'z': D('15.2')}) == (eye, None),
          ft.onto({'x': D('5.9'), 'y': D('20.2'), 'z': D('15.2')}))
    thirds = [("storey-a/line-a,line-b,up+0,0,0", "model-c/x,y,z+0,0,0"), ("storey-a/line-a,line-b,up+3,0,0", "model-c/x,y,z+1,0,0"),
              ("storey-a/line-a,line-b,up+0,1,0", "model-c/x,y,z+0,1,0"), ("storey-a/line-a,line-b,up+0,0,1", "model-c/x,y,z+0,0,1")]
    f3, _ = Frame.of('storey-a', thirds)
    got3, why3 = f3.world_of('storey-a/line-a,line-b,up+1,0,0')
    check("frame: a point that has no end in decimals (a third of a metre) is not carried, and says why",
          got3 is None and 'no end in decimals' in why3 and f3.world_of('storey-a/line-a,line-b,up+1.5,0,0')[0]
          == {'x': D('0.5'), 'y': D('0'), 'z': D('0')}, (got3, why3))
    plan = [("storey-a/line-a,line-b+0,0", "plan-a/page-bottom,page-left+0.081036,0.049864"),
            ("storey-a/line-a,line-b+11.04,26.8", "plan-a/page-bottom,page-left+0.214312,0.379256")]
    fp, _ = Frame.of('storey-a', plan)
    check("frame: two corners place a storey on its drawing, a scale and an offset on each line, exactly",
          fp.world_of('storey-a/line-a,line-b+11.04,26.8') == ({'page-bottom': D('0.214312'),
                                                               'page-left': D('0.379256')}, None),
          fp.world_of('storey-a/line-a,line-b+11.04,26.8'))
    flat = [(o, a) for o, a in unit[:3]] + [("storey-a/line-a,line-b,up+1,1,0", "model-a/x,y,z+11,21,12.6")]
    check("frame: points that do not place it exactly are refused by why: three for three lines, four in one plane",
          'only as 4' in Frame.of('storey-a', unit[:3])[1] and 'fewer dimensions' in Frame.of('storey-a', flat)[1],
          (Frame.of('storey-a', unit[:3])[1], Frame.of('storey-a', flat)[1]))
    check("frame: a position is read exactly as written (decimal_of, across_point)",
          decimal_of(Fraction(1, 3)) is None and decimal_of(Fraction(-1, 8)) == D('-0.125')
          and across_point('storey-a/line-a,line-b+0,0..1,1') is None and across_point(eye)[2][0] == Fraction(1, 5))

    # ---- THROUGH A CROSSWALK: a viewpoint's camera out and back, a field reading two roles (core 4.20)
    write('VOCAB.md', VIEW_VOCAB)
    write('beans/model-b.md', MODEL_B)
    write('beans/cam-1.md', text('beans/cam-1.md').replace('---\nThe camera.', LOOKS + '---\nThe camera.'))
    r = run(PY, 'bin/save.py', 'sam', 'RULE-CHANGE: the verb look and a viewpoint crosswalk; a turned model; the camera looks',
            '--body', '- action: RULE-CHANGE — VOCAB.md adds the verb look and the crosswalk test-viewpoint; wrote '
            '[[model-b]] and [[cam-1]]')
    check("gate: a crosswalk field reading two roles at once (`from: [from, to]`, `as: direction`) is the law's form",
          r.returncode == 0 and clean(), r.out[-1500:])
    r = run(PY, 'bin/export.py', 'test-viewpoint', 'cam-1', '--world', 'model-b')
    out = json.loads(r.stdout, parse_float=Decimal, parse_int=Decimal) if r.returncode == 0 else []
    cams = {str(x.get('id')): x.get('perspective_camera') for x in out}
    check("export: the camera's eye in the model's world, its direction the target less the eye, its up the storey's "
          "`up` line where none is said, each exact",
          cams.get('view') == {'camera_view_point': {'x': D('5.9'), 'y': D('20.2'), 'z': D('15.2')},
                               'camera_direction': {'x': D('-4'), 'y': D('3'), 'z': D('-2.6')},
                               'camera_up_vector': {'x': D('0'), 'y': D('0'), 'z': D('1')}}, (cams, r.out[-900:]))
    check("export: an up that is said is the point it names less the eye",
          (cams.get('tilted') or {}).get('camera_up_vector') == {'x': D('-1'), 'y': D('0'), 'z': D('1')}, cams)
    check("export: an eye that is an area has no one place: not carried, and listed by the account with why",
          'room-view' in cams and 'camera_view_point' not in (cams.get('room-view') or {})
          and 'not carried: cam-1: perspective_camera.camera_view_point:' in r.out and 'no one place' in r.out, r.out[-900:])
    r = run(PY, 'bin/export.py', 'test-viewpoint', 'cam-1')
    check("export: with no world given, no point is written, and each is listed", r.returncode == 0
          and 'camera_view_point' not in r.out.split('not carried')[0] and 'no world is given' in r.out, r.out[-900:])
    from core.check import garden_law
    LAWG = garden_law(G, G)
    placed = (lambda being: [(o, a) for o, a in turned if o.startswith(being + '/')])
    C = Carry(LAWG, 'test-viewpoint', placed=placed, onto='storey-a')
    being, sts, listed, _notes, _act, _h = C.into({'camera': 'cam-1', 'id': 'back', 'perspective_camera': {
        'camera_view_point': {'x': D('5.9'), 'y': D('20.2'), 'z': D('15.2')},
        'camera_direction': {'x': D('-4'), 'y': D('3'), 'z': D('-2.6')},
        'camera_up_vector': {'x': D('0'), 'y': D('0'), 'z': D('1')}}})
    roles = dict(sts[0][1]) if sts else {}
    why = dict(listed)
    check("import: the eye read back onto the storey's lines exactly; the target, which a direction has no point for, "
          "written `unknown` and the direction listed with why",
          being == 'cam-1' and roles.get('from') == eye and roles.get('to') == 'unknown'
          and 'no point of its own' in why.get('perspective_camera.camera_direction', '')
          and not any(f.startswith('perspective_camera.camera_direction.') for f in why), (being, sts, listed))
    triples = [(o, a.replace('+11,20,12.6', '+13,20,12.6')) for o, a in unit]
    C3 = Carry(LAWG, 'test-viewpoint', placed=lambda b: triples, onto='storey-a')
    _b, sts3, listed3, *_ = C3.into({'camera': 'cam-1', 'perspective_camera': {'camera_view_point': {
        'x': D('11'), 'y': D('20'), 'z': D('12.6')}}})
    check("import: a point whose place on the storey has no end in decimals is not carried, and listed",
          any(f == 'perspective_camera.camera_view_point' and 'no end in decimals' in w for f, w in listed3),
          (sts3, listed3))
    for name, old, new, says in (
            ("a field reading two roles through a conversion that reads one",
             '{ from: [from, to], as: direction }', '{ from: [from, to], as: world }', 'a conversion that reads two'),
            ("a conversion that reads two, given one role", '{ from: [from, to], as: direction }',
             '{ from: to, as: direction }', '`direction` reads two values'),
            ("a field reading two roles in a row that names no format", '    format: json\n    act: { verb: read }\n', '',
             'read both ways only'),
            ("a field reading a role its verb does not take", '{ from: [from, to], as: direction }',
             '{ from: [from, towards], as: direction }', '`towards` is no role of look')):
        ok, out = refused('VOCAB.md', old, new, 'law', says)
        check(f"law: {name} is refused", ok, out)
except Exception as e:
    import traceback
    traceback.print_exc()
    FAILS.append(f"the suite raised {type(e).__name__}: {e}")
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_across: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
