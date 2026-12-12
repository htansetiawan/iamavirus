"""Build deterministic v42 from the shipped v41 archive. Never overwrite a release."""
import argparse
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'tools'))
from package_release import ROOT, ASTRA, next_version, require_unused_version

BASE = ROOT / 'fable-submissions/iamavirus-v41-candidate-mist-c-pieceguard.zip'
PARENT_SHA = 'd8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3'
NAME = 'iamavirus-v42-candidate-mist-c-opening.zip'


def digest(b):
    return hashlib.sha256(b).hexdigest()


def build(dest):
    if next_version() != 42 or digest(BASE.read_bytes()) != PARENT_SHA:
        raise RuntimeError('Archive version or parent has changed')
    if dest.resolve() == ASTRA:
        require_unused_version(42)
    path = dest / NAME
    manifest = dest / 'v42-manifest.json'
    if path.exists() or manifest.exists():
        raise FileExistsError(path)
    with zipfile.ZipFile(BASE) as z:
        with tempfile.TemporaryDirectory() as tmp:
            original = Path(tmp) / 'main.c'
            original.write_bytes(z.read('src/main.c'))
            subprocess.run(['patch', '--batch', '--silent', '--fuzz=0', str(original),
                            str(HERE/'main.patch')], cwd=tmp, check=True)
            patched = original.read_bytes()
        assert b'opening_pick(book_key' in patched
        changed = {'src/main.c':patched,
                   'src/opening.h':(HERE/'opening.h').read_bytes(),
                   'src/openings.inc':(HERE/'openings.inc').read_bytes(),
                   'README.md':b'Astra v42 candidate, opening policy and safe recaptures. Parent follows.\n'
                               + z.read('README.md')}
        with zipfile.ZipFile(path, 'x') as out:
            for entry in z.infolist():
                content = changed[entry.filename] if entry.filename in changed else z.read(entry)
                out.writestr(copy.copy(entry), content)
            for name in sorted(changed.keys() - set(z.namelist())):
                meta = zipfile.ZipInfo(name, (2026,12,12,0,0,0))
                meta.compress_type = zipfile.ZIP_DEFLATED
                meta.external_attr = 0o100644 << 16
                out.writestr(meta, changed[name])
        with zipfile.ZipFile(path) as check:
            assert not check.testzip()
            assert set(check.namelist()) == set(z.namelist()) | set(changed)
            for key in check.namelist():
                assert check.read(key) == (changed[key] if key in changed else z.read(key))
                if key in z.namelist():
                    assert check.getinfo(key).external_attr == z.getinfo(key).external_attr
        info = dict(version=42, status='local candidate', arena_version=None,
                    archive=NAME, sha256=digest(path.read_bytes()), bytes=path.stat().st_size,
                    parent=BASE.name, parent_sha256=PARENT_SHA,
                    parent_mist_c='c1e92bd03990f913c5336bda414c6c25c8581a48',
                    changes={k:digest(v) for k,v in changed.items()},
                    inputs={k:digest((HERE/k).read_bytes()) for k in
                            ('main.patch','book.py','train-ids.txt','package.py')},
                    retained={k:digest(z.read(k)) for k in
                              ('run.sh','build.sh','src/movemodel.c','data/history.bin','bin/stockfish')})
    with manifest.open('x') as f:
        json.dump(info, f, indent=2)
        f.write('\n')
    print(info['sha256'], path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dest', type=Path, help='Existing output directory')
    build(parser.parse_args().dest)
