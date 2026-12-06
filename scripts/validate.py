#!/usr/bin/env python3
"""Validate the KW payload offline; no third-party packages or remote execution."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def payload_files(skill):
    files = {}
    for path in skill.rglob('*'):
        if path.is_symlink():
            raise ValueError(f'Symlink is not allowed: {path.relative_to(skill)}')
        if path.is_file() and path.relative_to(skill).as_posix() != 'manifest.json':
            files[path.relative_to(skill).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def validate(skill):
    skill = Path(skill)
    if skill.is_symlink() or not skill.is_dir():
        raise ValueError('Skill must be a real directory')
    text = (skill / 'SKILL.md').read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        raise ValueError('Missing YAML frontmatter')
    front, body = text[4:].split('\n---\n', 1)
    fields = dict(line.split(':', 1) for line in front.splitlines() if ':' in line)
    if set(fields) != {'name', 'description'} or fields['name'].strip() != 'kw':
        raise ValueError('Expected only name: kw and description')
    if len(fields['description'].strip()) < 25 or len(body.splitlines()) >= 500:
        raise ValueError('Description too short or body too large')
    manifest = json.loads((skill / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['name'] != 'kw' or manifest['version'] != '0.2.0':
        raise ValueError('Unexpected package identity')
    actual = payload_files(skill)
    if manifest['files_sha256'] != actual:
        raise ValueError('Payload differs from manifest (missing, extra or modified file)')
    for rel in actual:
        if not rel.endswith('.md'):
            continue
        doc = skill / rel
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', doc.read_text(encoding='utf-8')):
            if '://' in target or target.startswith('#'):
                continue
            dest = (doc.parent / target.split('#', 1)[0]).resolve()
            if not dest.is_relative_to(skill.resolve()) or not dest.is_file():
                raise ValueError(f'Broken or escaping link in {rel}: {target}')
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill', type=Path, default=ROOT / '.agents/skills/kw')
    args = parser.parse_args()
    try:
        manifest = validate(args.skill)
    except (OSError, ValueError, KeyError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print(f"PASS: KW {manifest['version']}; {len(manifest['files_sha256'])} payload files; hashes and links valid")
    print('Scope: static integrity only; host discovery and application behavior are not tested.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
