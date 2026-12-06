#!/usr/bin/env python3
"""Read-only local capability inventory; never run discovered tools or contact services."""
import argparse
import json
from pathlib import Path
import platform
import shutil
import sys

TOOLS = ('git', 'python3', 'node', 'npm', 'pnpm', 'yarn', 'docker', 'podman')
BROWSERS = ('chromium', 'chromium-browser', 'google-chrome', 'firefox')
PROJECT_FILES = ('package.json', 'package-lock.json', 'pnpm-lock.yaml', 'yarn.lock',
                 'pyproject.toml', 'requirements.txt', 'uv.lock', 'poetry.lock',
                 'go.mod', 'Cargo.toml', 'composer.json', 'composer.lock',
                 'Dockerfile', 'compose.yaml', 'compose.yml', 'docker-compose.yml')


def inventory(project, find=None):
    project = Path(project).expanduser()
    if not project.is_dir():
        raise ValueError('Project directory must exist')
    find = shutil.which if find is None else find
    tools = {name: {'status': 'DETECTADO' if find(name) else 'NÃO DETECTADO',
                    'execution': 'NÃO VERIFICADO'} for name in TOOLS}
    browser_names = [name for name in BROWSERS if find(name)]
    return {
        'schema_version': 1,
        'kw_version': '0.2.0',
        'scope': 'Local file/executable discovery only; no commands, network or secret reads',
        'os': platform.system(),
        'tools': tools,
        'browser_binaries': browser_names,
        'project_file_names': [name for name in PROJECT_FILES if (project / name).is_file()],
        'capabilities': {name: 'NÃO VERIFICADO' for name in (
            'docker_daemon', 'container_build', 'browser_session', 'network',
            'mcp', 'external_services', 'deployment_target', 'subagents')},
        'limits': {name: None for name in (
            'plan_usage_remaining', 'context_remaining', 'execution_time_remaining',
            'cpu_quota', 'memory_quota', 'disk_quota')},
        'next_step': 'Verify only capabilities required by the task through authorized host tools. '
                     'Unknown capabilities and limits must not be treated as available or unlimited.'
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        report = inventory(args.project)
    except (OSError, ValueError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
