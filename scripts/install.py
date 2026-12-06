#!/usr/bin/env python3
"""Copy KW to a project without network, dependency installs or silent overwrites."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import sys
import tempfile
import uuid

from validate import ROOT, validate


def reject_symlink_chain(path):
    for node in (path, *path.parents):
        if node.is_symlink():
            raise ValueError(f'Symlink destination is not allowed: {node}')


def install(project, source=None, replace=False, dry_run=False):
    source = Path(source) if source is not None else ROOT / '.agents/skills/kw'
    validate(source)
    source = source.resolve()
    project = Path(project).expanduser().absolute()
    reject_symlink_chain(project)
    if not project.is_dir():
        raise ValueError('Target project must already exist')
    project = project.resolve()
    target = project / '.agents/skills/kw'
    reject_symlink_chain(target)
    if target.resolve() == source:
        return {'status': 'already-current', 'target': str(target)}
    if target.resolve().is_relative_to(source) or source.is_relative_to(target.resolve()):
        raise ValueError('Source and destination must not contain each other')
    if target.exists():
        if not target.is_dir():
            raise ValueError('Existing destination is not a directory')
        try:
            same = validate(target) == validate(source)
        except (OSError, ValueError, KeyError):
            same = False
        if same:
            return {'status': 'already-current', 'target': str(target)}
        if not replace:
            raise ValueError('Existing KW differs; inspect it first, then use --replace-with-backup')
    if dry_run:
        return {'status': 'dry-run', 'target': str(target), 'would_backup': target.exists()}
    backup = None
    if target.exists():
        backups = project / '.agents/kw-backups'
        reject_symlink_chain(backups)
        backups.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        backup = backups / f'kw-{stamp}-{uuid.uuid4().hex[:10]}'
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix='.kw-stage-', dir=target.parent))
    try:
        staged = staging / 'kw'
        shutil.copytree(source, staged)
        validate(staged)
        # Recheck after staging, before the narrow rename sequence.
        reject_symlink_chain(target)
        if backup is not None:
            target.rename(backup)
        try:
            staged.rename(target)
        except OSError:
            if backup is not None and backup.exists() and not target.exists():
                backup.rename(target)
            raise
    finally:
        shutil.rmtree(staging)
    return {'status': 'installed', 'target': str(target), 'backup': str(backup) if backup else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--replace-with-backup', action='store_true')
    args = parser.parse_args()
    try:
        result = install(args.project, replace=args.replace_with_backup, dry_run=args.dry_run)
    except (OSError, ValueError, KeyError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print('AGENTS.md unchanged. Review and version the payload in the target project.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
