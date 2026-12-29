"""Private per-document review state. Only apply writes to the original."""
import argparse
import difflib
import os
from pathlib import Path
import shutil
import sys
import tempfile


def show_changes(before, after):
    if before == after:
        return
    lines = difflib.unified_diff(before.splitlines(), after.splitlines(),
                                 'reviewed', 'current', n=1, lineterm='')
    print('\n'.join(lines) or 'Line endings changed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['start', 'check', 'apply', 'finish'])
    parser.add_argument('path', type=Path, help='Original for start; returned draft path thereafter')
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.action == 'start':
        source = args.path.resolve(strict=True)
        data = source.read_bytes()
        text = data.decode('utf-8-sig')
        folder = Path(tempfile.mkdtemp(prefix='brainstorm-'))
        (folder / 'source').write_bytes(os.fsencode(source))
        (folder / 'reviewed').write_bytes(data)
        draft = folder / 'draft.md'
        draft.write_bytes(data)
        print(f'Draft: {draft}')
        print(text, end='')
        return

    draft = args.path.absolute()
    folder = draft.parent
    if draft.name != 'draft.md' or not folder.name.startswith('brainstorm-'):
        parser.error('Expected the draft path returned by start')
    source = Path(os.fsdecode((folder / 'source').read_bytes()))
    reviewed = folder / 'reviewed'
    before = reviewed.read_bytes()
    proposed = draft.read_bytes()
    if args.action == 'finish':
        if proposed != before:
            sys.exit('Unpublished draft; review before finishing.')
        for file in (draft, reviewed, folder / 'source', *folder.glob('pending-*')):
            file.unlink()
        folder.rmdir()
        return

    current = source.read_bytes()
    if current != before:
        show_changes(before.decode('utf-8'), current.decode('utf-8'))
        if proposed != before and proposed != current:
            with tempfile.NamedTemporaryFile(dir=folder, prefix='pending-', delete=False) as saved:
                saved.write(proposed)
        reviewed.write_bytes(current)
        draft.write_bytes(current)
        if proposed != before and proposed != current:
            sys.exit(f'Not applied. Reconcile {saved.name} with the refreshed draft, then apply.')
        return
    if args.action == 'check':
        if proposed != before:
            sys.exit('Unpublished edits in draft; review before applying.')
        return

    proposed.decode('utf-8')
    if proposed == before:
        return
    if source.stat().st_nlink != 1 or not os.access(source, os.W_OK):
        sys.exit('Cannot safely replace a hard-linked or read-only document.')
    out = tempfile.NamedTemporaryFile(dir=source.parent, delete=False)
    staged = Path(out.name)
    try:
        with out:
            out.write(proposed)
        shutil.copymode(source, staged)
        if source.read_bytes() != before:
            sys.exit('Not applied. Original changed; run check to reconcile.')
        os.replace(staged, source)
    finally:
        staged.unlink(missing_ok=True)
    reviewed.write_bytes(proposed)


if __name__ == '__main__':
    main()
