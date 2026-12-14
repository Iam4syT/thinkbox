"""Offline portfolio gate. Never execute commands named in a lab record."""
import argparse
import re
import hashlib
import json
import math
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ('AI Projects', 'Modern Workplace Solutions', 'Software Development')
REQUIRED = ('Agent-Release-Sandbox', 'Predictive-Maintenance-Triage', 'Retail-Shortage-Advisor')
PHASES = {
    'mobilise': 'operator problem baseline target',
    'govern': 'owner data risk authority stop',
    'prototype': 'version test outcome limitations',
    'deploy': 'pipeline environment canary rollback approval',
    'optimise': 'signal threshold response improvement review'
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def fields(obj, keys):
    for key in keys.split():
        value = obj[key]
        require(isinstance(value, str) and value.strip().lower() not in
                ('', 'todo', 'tbd', 'none', 'n/a', 'unknown', '-'), key)


def validate(folder):
    def read(name):
        file = (folder / name).resolve()
        require(file.is_relative_to(folder) and file.is_file(), name)
        data = file.read_bytes()
        require(data.strip(), name)
        return data
    doc = json.loads(read('lifecycle.json'))
    kind = doc['kind']
    require(kind in ('agent', 'model', 'software', 'manual'), 'classification')
    require(doc['scope'] == 'offline' and doc['release'] == 'hold', 'release authority')
    for phase, keys in PHASES.items():
        fields(doc[phase], keys)
    for name in ['README', 'LAB', 'EVALUATION', 'CONTRIBUTIONS', 'DEMO SCRIPT', 'CHANGELOG']:
        read(name + '.md')
    order = ['Problem', 'Quick start', 'How it works', 'Results', 'Limits', 'Explore']
    headings = re.findall(r'^## (.+)$', read('README.md').decode(), re.M)
    require([h for h in headings if h in order] == order, 'README sections')
    plan = read('OPERATIONS.md').decode()
    require('```mermaid' in plan and '-->' in plan and '## Production plan' in plan, 'architecture or plan')
    paths = set()
    for role in ('source', 'tests', 'fixture', 'evidence'):
        item = doc['artifacts'][role]
        path = item['path']
        require(hashlib.sha256(read(path)).hexdigest() == item['sha256'], 'changed '+role)
        paths.add((folder/path).resolve())
    require(len(paths) == 4, 'distinct artifacts')
    if folder.name == 'Agent-Release-Sandbox' or 'agentops' in doc:
        require(kind == 'agent', 'agent classification')
    if kind in ('agent', 'model'):
        fields(doc['versions'], 'model data policy')
        fields(doc['monitoring'], 'trace quality latency cost data_drift concept_drift')
    if kind == 'agent':
        fields(doc['versions'], 'agent prompt tools')
        fields(doc['agentops'], 'permissions refusal override handoff')
        evidence = json.loads(read(doc['artifacts']['evidence']['path']))
        require(evidence['status'] == 'rolled_back' and evidence['final_active']=='baseline-v1', 'rollback')
        require([e['traffic_percent'] for e in evidence['events']] == [
            {'baseline-v1':100,'candidate-v2':0},{'baseline-v1':90,'candidate-v2':10},
            {'baseline-v1':100,'candidate-v2':0}], 'traffic recovery')
        limits = evidence['limits']
        for phase in ('baseline','preflight','canary','rollback_check'):
            panel = evidence[phase]
            require(type(panel['events']) is int and panel['events'] > 0, 'empty panel')
            failures = set()
            for key in ('quality','safety','p95_ms','mean_cost_microusd','drift_tv'):
                v, bound = panel['metrics'][key], limits[key]
                require(all(type(x) in (int,float) and math.isfinite(x) and x>=0 for x in (v,bound)), key)
                if key in ('quality','drift_tv'):
                    require(max(v,bound)<=1, key)
                if key=='safety':
                    require(bound==0, 'unsafe policy')
                if (v < bound if key=='quality' else v > bound):
                    failures.add(key)
            require(failures==set(panel['failed']) and panel['passed'] is (not failures)
                    and bool(failures)==(phase=='canary'), 'metric mismatch '+phase)


    manifest = doc['checksums']
    required = {str(f.relative_to(folder)) for f in folder.rglob('*')
                if f.is_file() and f.suffix in ('.py','.json','.bicep')
                and f != folder/'lifecycle.json' and 'node_modules' not in f.parts}
    require(required.issubset(manifest), 'missing source or evidence digest')
    for file, digest in manifest.items():
        require(hashlib.sha256(read(file)).hexdigest() == digest, 'stale file '+file)


def changed(base):
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=ROOT).decode().split(chr(0))
    files = git('diff','--name-only','-z',base,'--',*CATEGORIES)
    files += git('ls-files','-o','--exclude-standard','-z','--',*CATEGORIES)
    for name in filter(None,files):
        p = ROOT/name
        if len(p.relative_to(ROOT).parts)<3:
            continue
        primary = ROOT.joinpath(*Path(name).parts[:2])
        if not primary.exists():
            continue
        yield next((a for a in p.parents if a.is_relative_to(primary) and
                    ((a/'LAB.md').exists() or (a/'lifecycle.json').exists())),primary)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--base')
    parser.add_argument('--all', action='store_true')
    parser.add_argument('labs',nargs='*')
    args = parser.parse_args()
    targets = {ROOT/'AI Projects'/s for s in REQUIRED}
    targets.update(ROOT/s for s in args.labs)
    targets.update(p.parent for c in CATEGORIES for p in (ROOT/c).rglob('lifecycle.json'))
    if args.all:
        targets.update(p.parent for c in CATEGORIES for f in ('LAB.md','CONTRIBUTIONS.md')
                       for p in (ROOT/c).rglob(f))
    if args.base:
        targets.update(changed(args.base))
    failed = False
    for lab in sorted(targets):
        try:
            require(lab.resolve().is_relative_to(ROOT), 'outside repository')
            validate(lab.resolve())
            print('Evidence checks passed',lab.relative_to(ROOT))
        except (ValueError, TypeError, KeyError, OSError) as error:
            print('HOLD',lab,error)
            failed=True
    raise SystemExit(int(failed))
