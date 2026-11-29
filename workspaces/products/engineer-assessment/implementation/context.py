#!/usr/bin/env python3
"""Source-bound EA planning context in the Lab; never a native admission route."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit
import uuid

import jsonschema

HOME = Path(__file__).resolve().parents[1]
LAB = HOME.parents[2]
AREAS = ('product', 'project', 'work', 'authority', 'ontology', 'architecture', 'implementation', 'docs')
CATALOG_REF = 'model/work-management/catalog.json'
CONTEXT_REF = 'model/work-management/context.json'
FLOW_REF = 'model/work-management/flow-bindings.json'
MANIFEST_REF = 'model/work-management/MANIFEST.json'
WORK_SCHEMA_REF = 'model/work-management/contracts/work-v1.schema.json'
WORK_SCHEMA_SHA256 = 'b623ba1dc0c3d46185fba2a0cc5dc8ab681a6c1113ec7ace6bf89ab7e3dce8e8'
PRODUCT_ID = 'EA-PRODUCT-001'
PROJECT_IDS = {'project:ea-research-001', 'project:ea-gtm-001'}
LIMITS = {'files': 1000, 'file_bytes': 8 * 1024 * 1024, 'total_bytes': 40 * 1024 * 1024}
LINEAR_MAX_AGE = dt.timedelta(hours=24)
LINEAR_SNAPSHOT_LIMIT = 2 * 1024 * 1024
EXPORT_REF = 'model/work-management/plan-export.json'


class Refused(ValueError):
    pass


def need(value, message):
    if not value:
        raise Refused(message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def safe_ref(ref):
    need(isinstance(ref, str), 'Source reference must be a string')
    path = PurePosixPath(ref)
    need(path.parts and not path.is_absolute() and path.as_posix() == ref
         and '\\' not in ref and not any(p in {'.', '..', '.git', '.local', 'output', 'node_modules', 'secrets', 'recordings', 'transcripts'} for p in path.parts),
         'Unsafe source reference: ' + ref)
    explicit_planning = {'tools/work_catalog.py', 'tools/build_product_work_migration.py', 'model/work-management/verify_catalog.py',
                         'web/FRONTEND-DAG.md', 'web/frontend-dag.json', 'web/docs/FOUR-COHORT-LAB.md',
                         'web/docs/PROCESS-FIXTURE-DEMO.md', 'research/HUMAN-OUTCOME-VALIDATION.md',
                         'research/N10-STUDY-PREPARATION-2026-11-18.md'}
    if ref in explicit_planning:
        return path
    need(path.suffix.lower() in {'.json', '.md', '.yaml', '.yml'}, 'Only planning documents are imported: ' + ref)
    need(path.parts[0] in {'product', 'model', 'design', 'workspaces', 'software', 'README.md', 'authority'}, 'Source outside planning namespace: ' + ref)
    need(path.name not in {'auth.json', 'credentials.json'} and not path.name.startswith('.env'), 'Sensitive source is forbidden')
    return path


def local_source(root, ref):
    pure = safe_ref(ref)
    result = root.joinpath(*pure.parts)
    need(result.resolve().is_relative_to(root.resolve()), 'Source escaped its repository: ' + ref)
    need(not any(root.joinpath(*pure.parts[:i]).is_symlink() for i in range(1, len(pure.parts) + 1)), 'Symlinked source: ' + ref)
    need(result.is_file(), 'Missing source: ' + ref)
    return result


def write(path, raw, *, immutable=False):
    need(path.resolve().is_relative_to(HOME.resolve()), 'Destination outside hosted Product home')
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.is_symlink(), 'Symlinked destination')
    if path.exists() and path.read_bytes() == raw:
        return
    need(not immutable or not path.exists(), 'Immutable source cut differs: ' + str(path))
    temporary = path.with_name(path.name + '.pending-' + str(os.getpid()))
    with temporary.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def entries(value):
    """Read the authored work export's explicitly enumerated file bindings."""
    need(isinstance(value, list), 'Work export bindings must be an explicit list')
    for item in value:
        need(isinstance(item, dict), 'Invalid work export binding')
        ref = item.get('ref', item.get('source_ref'))
        digest = item.get('sha256', item.get('source_sha256'))
        need(isinstance(ref, str) and isinstance(digest, str), 'Incomplete work export binding')
        yield ref, digest, item.get('bytes')


def collect(source_root):
    source_root = source_root.resolve()
    need(source_root.is_dir() and not source_root.is_symlink(), 'Source repository is unavailable')
    source_manifest = read_json(local_source(source_root, MANIFEST_REF))
    declared = {}
    for group in ('inputs', 'artifacts'):
        for ref, digest, length in entries(source_manifest[group]):
            need(ref not in declared or declared[ref] == (digest, length), 'Conflicting source export binding')
            declared[ref] = (digest, length)
    refs = set(declared) | {MANIFEST_REF, CATALOG_REF, CONTEXT_REF, WORK_SCHEMA_REF,
        'product/product.json', 'model/lab-records/product-thesis.json',
        'model/lab-records/project-identity.json', 'model/lab-records/project-gtm.json',
        'model/PRODUCT-MODEL.md', 'model/PRODUCT-SUCCESS-METRICS.md', 'model/PRODUCT-RESEARCH-TRACE.md',
        'model/VEMLOK-BUSINESS-MODEL.md', 'workspaces/config.json', 'workspaces/REGISTRY.json',
        'workspaces/product/STATE.json', 'workspaces/projects/research/STATE.json', 'workspaces/projects/gtm/STATE.json',
        'design/product-experience/source.json', 'design/product-experience/map.json',
        'design/journey-graph/graph.json', 'design/evolution/source.json', 'design/source.json',
        'model/work-management/product-work/ea-employer-journey-proof.json',
        'model/work-management/product-work-migration.json',
        'tools/build_product_work_migration.py',
        'model/work-management/work-v2/index.json', 'model/carriers/work/v2/schema.json',
        'workspaces/product/WORK.json', 'workspaces/projects/research/WORK.json',
        'workspaces/projects/gtm/WORK.json',
        'model/work-management/linear-coverage.json', 'model/work-management/native-store-plan.json',
        'model/work-management/CONTINUOUS-IMPLEMENTATION-DAG.json',
        'model/ats-platform/journey-proof/bindings.json',
        'model/ats-platform/journey-proof/runs/2026-11-19-local.json'}
    refs |= {f'model/lab-records/goal-{i:02}.json' for i in range(1, 9)}
    refs |= {f'model/lab-records/capability-{i:02}.json' for i in range(1, 8)}
    migration = read_json(local_source(source_root, 'model/work-management/product-work-migration.json'))
    refs.update(move['product_work_ref'] for move in migration['moves'])
    graph = read_json(local_source(source_root, 'design/journey-graph/graph.json'))
    refs.update(graph['meta']['sourceFiles'])
    authored = read_json(local_source(source_root, 'design/evolution/source.json'))
    ux_ids = {uid for row in authored['journeys'] for uid in row['uxRecordIds']}
    refs.update(f'design/records/{uid}/record.json' for uid in ux_ids)
    need(len(refs) <= LIMITS['files'], 'Planning source count exceeds bound')
    materials, total = {}, 0
    for ref in sorted(refs):
        path = local_source(source_root, ref)
        raw = path.read_bytes()
        total += len(raw)
        need(len(raw) <= LIMITS['file_bytes'] and total <= LIMITS['total_bytes'], 'Planning source byte bound exceeded')
        if ref in declared:
            digest, length = declared[ref]
            need(sha(raw) == digest and (length is None or length == len(raw)), 'Work export source drift: ' + ref)
        materials[ref] = raw
    return materials


def ready(task):
    readiness = task.get('readiness', {})
    return readiness.get('state', '').lower() == 'ready' and readiness.get('publishable') is True


def verify_journey_pickups(tasks, flow, graph, materials):
    """Check navigation to a candidate task, without asserting execution or completion."""
    journeys = {row['id']: row for row in graph['journeys']}
    pickups, candidates = {}, {}
    for task in tasks:
        primary = task.get('primary_journey_ref')
        candidate = task.get('candidate_journey_ref')
        scenario_refs = task.get('journey_scenarios', [])
        need(all(value is None or (isinstance(value, str) and value) for value in (primary, candidate)),
             'Invalid journey pickup identity')
        if primary:
            need(primary in journeys and primary in task['journey_refs'] and primary not in pickups
                 and not candidate and ready(task), 'Invalid or duplicate primary journey pickup')
            ref = f'design/journey-graph/reviews/{primary}.json'
            need(ref in materials, 'Journey pickup lacks pinned Walkthrough source: ' + ref)
            review = strict_json(materials[ref])
            effects = {(step['id'], effect['id']) for step in journeys[primary]['steps'] for effect in step['effects']}
            expected = {row['id']: [{'step': beat['step'], 'effect': beat['effect']} for beat in row['beats']]
                        for row in review['scenarios']}
            received = {}
            need(review['journey'] == primary and isinstance(scenario_refs, list) and len(scenario_refs) == 3
                 and len(expected) == 3, 'Journey pickup does not bind the three source Walkthroughs')
            for row in scenario_refs:
                need(isinstance(row, dict) and set(row) == {'journey', 'scenario', 'beats'}
                     and row['journey'] == primary and isinstance(row['scenario'], str)
                     and row['scenario'] not in received,
                     'Duplicate or cross-journey Walkthrough binding')
                received[row['scenario']] = row['beats']
                need(isinstance(row['beats'], list) and all(
                    isinstance(beat, dict) and set(beat) == {'step', 'effect'}
                    and all(isinstance(value, str) for value in beat.values())
                    and (beat['step'], beat['effect']) in effects for beat in row['beats']),
                     'Journey pickup cites an unknown graph effect')
            need(received == expected, 'Journey pickup differs from exact ordered Walkthrough effects')
            pickups[primary] = task['id']
        elif candidate:
            need(candidate not in journeys and candidate not in candidates and not task['journey_refs']
                 and not scenario_refs and ready(task), 'Invalid or duplicate candidate journey pickup')
            candidates[candidate] = task['id']
        else:
            need(not scenario_refs, 'Walkthrough binding has no primary journey')
    if pickups or 'journey_pickup_work_refs' in flow:
        need(set(pickups) == set(journeys) and flow.get('journey_pickup_work_refs') == pickups,
             'Journey pickup map must cover every source journey exactly once')
    need(flow.get('candidate_journey_work_refs', {}) == candidates, 'Candidate journey pickup map differs')


def derive(materials, cut):
    load = lambda ref: json.loads(materials[ref].decode('utf-8-sig'))
    product = load('product/product.json')
    need(product['product_id'] == PRODUCT_ID and product['authority_effect'] == 'none', 'Wrong Product identity or authority')
    projects = [load('model/lab-records/' + ref) for ref in ('project-identity.json', 'project-gtm.json')]
    need({p['project_id'] for p in projects} == PROJECT_IDS, 'Wrong Project identities')
    need(all(p.get('authority_effect') == 'none' and p.get('schema_version') == 'cyberalchemy-lab-project-identity/v1' for p in projects), 'Invalid candidate Project source')
    goal_owners = {}
    for state_ref in ('workspaces/projects/research/STATE.json', 'workspaces/projects/gtm/STATE.json'):
        state = load(state_ref)
        for item in state['records']:
            if item['source_ref'].startswith('model/lab-records/goal-'):
                need(sha(materials[item['source_ref']]) == item['source_sha256'], 'Goal ownership source drift')
                goal_owners[item['source_ref']] = state['subject_ref']
    goals = []
    for i in range(1, 9):
        ref = f'model/lab-records/goal-{i:02}.json'
        g = load(ref)
        need(ref in goal_owners, 'Unowned Goal')
        need(g.get('authority_effect') == 'none' and g.get('schema_version') == 'cyberalchemy-lab-goal/v1', 'Invalid candidate Goal source')
        goals.append({'id': g['goal_id'], 'source_identity': g['goal_id'] + '@' + g['version'], 'title': g['name'],
                      'project_ref': goal_owners[ref], 'record': g, 'source_ref': ref})
    membership = {g['id']: g['project_ref'] for g in goals}
    catalog = load(CATALOG_REF)
    tasks = catalog['tasks']
    need(isinstance(tasks, list) and bool(tasks), 'Work catalogue is empty')
    ids, strict_work = set(), {}
    need(sha(materials[WORK_SCHEMA_REF]) == WORK_SCHEMA_SHA256, 'Selected Work contract changed')
    schema = load(WORK_SCHEMA_REF)
    for task in tasks:
        need(task['id'] not in ids, 'Duplicate Work identity')
        ids.add(task['id'])
        need(task['project_ref'] in PROJECT_IDS and bool(task['goal_refs']), 'Work missing Project/Goal context')
        need(all(membership.get(g) == task['project_ref'] for g in task['goal_refs']), 'Work crosses Goal ownership')
        need(task['work_ref'] in materials and task['contract_ref'] in materials, 'Work or detailed contract missing')
        record = load(task['work_ref'])
        jsonschema.Draft202012Validator(schema).validate(record)
        need(record['node_id'] == task['id'] and record['payload']['project_ref'] == task['project_ref']
             and set(record['payload']['goal_refs']) == set(task['goal_refs']), 'Work carrier differs from catalogue')
        need(all(r['counterpart_ref'] == task['project_ref'] for r in record['relation_refs']), 'Work relation crosses Project ownership')
        strict_work[task['id']] = record
    for task in tasks:
        need(all(dep in ids for dep in task.get('dependencies', [])), 'Work dependency has no record')
    experience = load('design/product-experience/map.json')
    flow = load(FLOW_REF)
    need(flow.get('schema_version') == 'ea.work-flow-bindings/v1-candidate'
         and flow.get('authority_effect') == 'none' and flow.get('product_ref') == PRODUCT_ID
         and flow.get('catalog_ref') == CATALOG_REF and flow.get('context_ref') == CONTEXT_REF,
         'Work flow binding identity or authority differs')
    need(flow.get('work_count') == len(tasks) and len(flow.get('bindings', [])) == len(tasks),
         'Work flow binding coverage differs')
    need(flow.get('project_refs') == sorted(PROJECT_IDS)
         and flow.get('goal_refs') == sorted(g['id'] for g in goals)
         and flow.get('experience_family_refs') == sorted(f['id'] for f in experience['canvas']['families']),
         'Work flow context coverage differs')
    family_by_journey = {j['id']: f['id'] for f in experience['canvas']['families'] for j in f['journeys']}
    capabilities_by_family = {f['id']: sorted({ref.split('@', 1)[0] for ref in f['capabilityRefs']})
                              for f in experience['canvas']['families']}
    task_by_id = {task['id']: task for task in tasks}
    seen_bindings = set()
    for binding in flow['bindings']:
        identity = binding.get('work_ref')
        need(identity in task_by_id and identity not in seen_bindings, 'Unknown or duplicate Work flow binding')
        seen_bindings.add(identity)
        task = task_by_id[identity]
        families = sorted({family_by_journey[j] for j in task['journey_refs']})
        capabilities = sorted({cap for family in families for cap in capabilities_by_family[family]})
        need(binding.get('work_record_ref') == task['work_ref'] and binding.get('contract_ref') == task['contract_ref']
             and binding.get('source_group') == task['source_group'] and binding.get('project_ref') == task['project_ref']
             and binding.get('goal_refs') == sorted(task['goal_refs'])
             and binding.get('journey_refs') == sorted(task['journey_refs'])
             and binding.get('experience_family_refs') == families
             and binding.get('capability_relevance_refs') == capabilities
             and binding.get('source_input_refs') == sorted(task['inputs'])
             and binding.get('source_evidence_refs') == sorted(task['evidence_refs'])
             and binding.get('dependency_work_refs') == sorted(task['dependencies'])
             and binding.get('readiness') == task['readiness']['state']
             and binding.get('publishable') == task['readiness']['publishable'],
             'Work flow binding differs from source Work or experience')
        need(binding.get('assignment_ref') is None and binding.get('agent_session_ref') is None
             and binding.get('agent_action_refs') == [] and binding.get('work_outcome_assessment_ref') is None,
             'Source context cannot assert an Agent execution or Work outcome')
        need(all(binding.get(field, default) == task.get(field, default) for field, default in
                 (('primary_journey_ref', None), ('candidate_journey_ref', None), ('journey_scenarios', []))),
             'Work flow Walkthrough binding differs from the catalogue')
    journey_work = {journey: sorted(t['id'] for t in tasks if journey in t['journey_refs'])
                    for journey in sorted(family_by_journey)}
    need(flow.get('journey_work_refs') == journey_work
         and flow.get('journeys_without_explicit_work') == sorted(j for j, work in journey_work.items() if not work)
         and flow.get('work_without_explicit_journey') == sorted(t['id'] for t in tasks if not t['journey_refs']),
         'Work flow journey reverse links differ')
    capabilities = [load(f'model/lab-records/capability-{i:02}.json') for i in range(1, 8)]
    product_work = load('model/work-management/product-work/ea-employer-journey-proof.json')
    migration = load('model/work-management/product-work-migration.json')
    work_v2 = load('model/work-management/work-v2/index.json')
    journey_proof = load('model/ats-platform/journey-proof/bindings.json')
    need(migration['schema_version'] == 'ea.product-work-migration/v1'
         and migration['authority_effect'] == 'none' and migration['count'] == len(migration['moves']) == 87
         and migration['source_catalog']['sha256'] == sha(materials[CATALOG_REF])
         and migration['selection_source']['sha256'] == sha(materials['tools/build_product_work_migration.py']),
         'Product Work migration source or catalogue pin differs')
    moved_ids = {move['work_id'] for move in migration['moves']}
    need(len(moved_ids) == len(migration['moves']) and moved_ids <= set(task_by_id),
         'Moved Work identities are duplicated or absent from the source catalogue')
    product_candidates = [product_work]
    for move in migration['moves']:
        source = load(move['product_work_ref'])
        task = task_by_id[move['work_id']]
        need(sha(materials[move['product_work_ref']]) == move['product_work_sha256']
             and source['work_id'] == move['work_id']
             and source['target']['kind'] == 'product'
             and source['target']['capability_refs'] == [move['capability_ref']]
             and source['migration']['from_project_ref'] == task['project_ref']
             and source['migration']['from_goal_refs'] == task['goal_refs']
             and source['migration']['legacy_work_sha256'] == sha(materials[task['work_ref']])
             and source['migration']['legacy_contract_sha256'] == sha(materials[task['contract_ref']]),
             'Moved Product Work contradicts its source lineage')
        product_candidates.append(source)
    active_project_tasks = [task for task in tasks if task['id'] not in moved_ids]
    need(product_work['target']['kind'] == 'product'
         and product_work['target']['product_ref'] == product['product_id'] + '@' + product['version']
         and set(product_work['target']['capability_refs']) <= {row['node_id'] for row in capabilities}
         and product_work['work_id'] not in task_by_id,
         'Product Work source target or identity is invalid')
    need(work_v2['count'] == len(tasks) + 1
         and {row['node_id'] for row in work_v2['work']} == set(task_by_id) | {product_work['work_id']}
         and {row['node_id'] for row in work_v2['work'] if row['target']['kind'] == 'project'} == {task['id'] for task in active_project_tasks}
         and {row['node_id'] for row in work_v2['work'] if row['target']['kind'] == 'product'} == {row['work_id'] for row in product_candidates}
         and work_v2['lab_admission'] == 'not-performed',
         'Work/v2 candidate index does not close over Project and Product Work')
    workspace_work_views = {ref: load(ref) for ref in (
        'workspaces/product/WORK.json', 'workspaces/projects/research/WORK.json',
        'workspaces/projects/gtm/WORK.json')}
    need({ref: view['work_count'] for ref, view in workspace_work_views.items()} == {
        'workspaces/product/WORK.json': 88, 'workspaces/projects/research/WORK.json': 22,
        'workspaces/projects/gtm/WORK.json': 32}, 'Workspace Work ownership view counts differ')
    need({row['work_id'] for view in workspace_work_views.values() for row in view['work']} ==
         {row['node_id'] for row in work_v2['work']}, 'Workspace Work views do not cover active Work')
    for view in workspace_work_views.values():
        need(view['active_work_index']['sha256'] == sha(materials['model/work-management/work-v2/index.json'])
             and view['migration_source']['sha256'] == sha(materials['model/work-management/product-work-migration.json'])
             and all(row['source_sha256'] == sha(materials[row['source_ref']]) for row in view['work']),
             'Workspace Work view source bytes differ')
    need(journey_proof['binding_count'] == 21
         and {row['journey_id'] for row in journey_proof['bindings']} == {row['journeyId'] for row in load('design/evolution/source.json')['journeys']},
         'Journey proof binding does not close over canonical journeys')
    graph = load('design/journey-graph/graph.json')
    verify_journey_pickups(tasks, flow, graph, materials)
    return {'schema_version': 'ea.lab-source-context/v1', 'kind': 'source-owned-product-work-context',
        'workspace_ref': 'workspace:engineer-assessment:lab', 'product_ref': product['product_id'],
        'product_source_identity': product['product_id'] + '@' + product['version'], 'source_cut': cut,
        'product': product, 'thesis': load('model/lab-records/product-thesis.json'),
        'projects': projects, 'goals': goals, 'capabilities': capabilities,
        'experiences': experience['canvas']['families'], 'journeys': graph['journeys'], 'tasks': active_project_tasks,
        'source_tasks': tasks, 'work_records': strict_work, 'product_work_candidates': product_candidates,
        'product_work_migration': migration, 'workspace_work_views': workspace_work_views,
        'work_v2_candidate_index': work_v2, 'journey_proof_bindings': journey_proof,
        'flow_bindings': flow, 'authority_effect': 'none',
        'claim_ceiling': 'Source-bound candidate planning context; not native instance admission, task execution, Goal achievement, Product validation or authority.'}


def construct(source_root):
    materials = collect(source_root)
    bindings = [{'ref': ref, 'sha256': sha(raw), 'bytes': len(raw)} for ref, raw in sorted(materials.items())]
    identity = {'schema_version': 'ea.lab-planning-source-cut/v1', 'product_ref': PRODUCT_ID, 'files': bindings,
                'authority_effect': 'none'}
    cut = sha(encoded(identity))
    manifest = {**identity, 'cut_sha256': cut}
    return cut, manifest, materials, derive(materials, cut)


def refresh(source_root):
    cut, manifest, materials, index = construct(source_root)
    base = HOME / 'source-cuts' / cut
    for ref, raw in materials.items():
        write(base / 'files' / ref, raw, immutable=True)
    write(base / 'SOURCE-CUT.json', encoded(manifest), immutable=True)
    for i, goal in enumerate(index['goals'], 1):
        write(HOME / 'work/goals' / f'goal-{i:02}.json', materials[goal['source_ref']])
    write(HOME / 'product/identity.json', materials['product/product.json'])
    write(HOME / 'product/thesis.json', materials['model/lab-records/product-thesis.json'])
    for ref, name in (('project-identity.json', 'research.json'), ('project-gtm.json', 'gtm.json')):
        write(HOME / 'project' / name, materials['model/lab-records/' + ref])
    write(HOME / 'work/CONTEXT.json', encoded(index))
    pointer = {'schema_version': 'ea.lab-source-context-pointer/v1', 'source_cut': cut,
               'manifest_ref': f'source-cuts/{cut}/SOURCE-CUT.json', 'manifest_sha256': sha(encoded(manifest)),
               'source_root': str(source_root.resolve()), 'context_ref': 'work/CONTEXT.json',
               'context_sha256': sha(encoded(index)), 'authority_effect': 'none',
               'native_instance_admission': 'not-performed', 'operational_assignment': 'separate-linear-collaboration-state'}
    write(HOME / 'authority/SOURCE-CONTEXT.json', encoded(pointer))
    return summary(index, 'refreshed')


def retained():
    pointer = read_json(HOME / 'authority/SOURCE-CONTEXT.json')
    cut = pointer['source_cut']
    need(len(cut) == 64 and all(c in '0123456789abcdef' for c in cut), 'Invalid source cut')
    need(pointer['manifest_ref'] == f'source-cuts/{cut}/SOURCE-CUT.json', 'Source pointer escaped its cut')
    raw = (HOME / pointer['manifest_ref']).read_bytes()
    need(sha(raw) == pointer['manifest_sha256'], 'Retained source manifest drift')
    manifest = json.loads(raw)
    identity = {k: v for k, v in manifest.items() if k != 'cut_sha256'}
    need(sha(encoded(identity)) == cut == manifest['cut_sha256'], 'Source cut identity drift')
    materials = {}
    for binding in manifest['files']:
        ref = binding['ref']
        safe_ref(ref)
        p = HOME / 'source-cuts' / cut / 'files' / ref
        need(not p.is_symlink() and p.resolve().is_relative_to((HOME / 'source-cuts' / cut / 'files').resolve()), 'Escaped retained source')
        contents = p.read_bytes()
        need(sha(contents) == binding['sha256'] and len(contents) == binding['bytes'], 'Retained source bytes changed: ' + ref)
        materials[ref] = contents
    index = derive(materials, cut)
    need((HOME / pointer['context_ref']).read_bytes() == encoded(index)
         and sha(encoded(index)) == pointer['context_sha256'], 'Hosted context projection drift')
    for i, goal in enumerate(index['goals'], 1):
        need((HOME / 'work/goals' / f'goal-{i:02}.json').read_bytes() == materials[goal['source_ref']], 'Hosted Goal mirror drift')
    need((HOME / 'product/identity.json').read_bytes() == materials['product/product.json'], 'Hosted Product mirror drift')
    need((HOME / 'product/thesis.json').read_bytes() == materials['model/lab-records/product-thesis.json'], 'Hosted Thesis mirror drift')
    for ref, name in (('project-identity.json', 'research.json'), ('project-gtm.json', 'gtm.json')):
        need((HOME / 'project' / name).read_bytes() == materials['model/lab-records/' + ref], 'Hosted Project mirror drift')
    return pointer, index


def summary(index, status):
    return {'status': status, 'workspace_ref': index['workspace_ref'], 'source_cut': index['source_cut'],
            'projects': len(index['projects']), 'goals': len(index['goals']), 'tasks': len(index['tasks']),
            'product_work': len(index['product_work_candidates']), 'historical_source_tasks': len(index['source_tasks']),
            'ready_tasks': sum(ready(t) for t in index['tasks']), 'experiences': len(index['experiences']), 'journeys': len(index['journeys']),
            'work_flow_bindings': len(index['flow_bindings']['bindings']),
            'journey_pickups': len(index['flow_bindings'].get('journey_pickup_work_refs', {})),
            'candidate_journey_pickups': len(index['flow_bindings'].get('candidate_journey_work_refs', {})),
            'journeys_without_explicit_work': index['flow_bindings']['journeys_without_explicit_work'],
            'work_without_explicit_journey': len(index['flow_bindings']['work_without_explicit_journey']),
            'authority_effect': 'none', 'native_instance_admission': 'not-performed'}


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            need(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=pairs)


def linear_digest(value):
    return sha(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())


def observed_time(value, now):
    need(isinstance(value, str), 'Linear observation timestamp missing')
    stamp = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    need(stamp.tzinfo is not None, 'Linear observation timestamp must have a timezone')
    need(dt.timedelta(seconds=-300) <= now - stamp <= LINEAR_MAX_AGE,
         'Linear observations are stale or from the future; pull and import again')
    return stamp


def check_linear_url(value, workspace, kind):
    parts = urlsplit(value)
    slug = workspace.get('urlKey')
    path = unquote(parts.path).strip('/').split('/')
    need(isinstance(slug, str) and re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,62}', slug)
         and parts.scheme == 'https' and parts.netloc == 'linear.app'
         and path[:2] == [slug, kind] and len(path) >= 3
         and not parts.query and not parts.fragment
         and all(part not in {'', '.', '..'} and '\\' not in part for part in path),
         'Linear observation URL leaves the expected workspace or entity type')


def linear_snapshot(raw, index, workspace_id, team_id, *, now=None):
    """Validate a collaboration observation against the retained canonical source."""
    need(len(raw) <= LINEAR_SNAPSHOT_LIMIT, 'Linear observation snapshot exceeds bound')
    for value in (workspace_id, team_id):
        need(isinstance(value, str) and str(uuid.UUID(value)) == value, 'Expected Linear scope must use exact UUIDs')
    snapshot = strict_json(raw)
    need(isinstance(snapshot, dict), 'Linear snapshot must be an object')
    need(snapshot.get('schema_version') == 'ea.linear-observations/v1', 'Unsupported Linear observations')
    need(snapshot.get('workspace_ref') == index['workspace_ref'] and snapshot.get('product_ref') == index['product_ref'],
         'Linear observations target another Lab workspace or Product')
    need(isinstance(snapshot.get('workspace'), dict) and snapshot['workspace'].get('id') == workspace_id and snapshot.get('team_id') == team_id,
         'Linear workspace/team scope differs from the explicit expected scope')
    need(snapshot.get('authority_effect') == 'none', 'Linear observations cannot grant authority')
    clock = now or dt.datetime.now(dt.timezone.utc)
    stamp = observed_time(snapshot.get('observed_at'), clock)
    base = HOME / 'source-cuts' / index['source_cut'] / 'files'
    source = snapshot.get('source', {})
    need(isinstance(source, dict), 'Linear source provenance must be an object')
    export_raw = (base / EXPORT_REF).read_bytes()
    export = strict_json(export_raw)
    need(source.get('export_ref') == EXPORT_REF and source.get('export_sha256') == sha(export_raw)
         and source.get('export_content_hash') == linear_digest(export)
         and source.get('manifest_ref') == MANIFEST_REF
         and source.get('manifest_sha256') == sha((base / MANIFEST_REF).read_bytes()),
         'Linear observation source is stale or lacks exact provenance')
    entities = {}
    for kind, record_type, rows in (('project', 'project', export['projects']), ('issue', 'goal', export['goals']),
                                    ('issue', 'task', export['work_items'])):
        for row in rows:
            identity = row.get('canonical_id', row.get('work_id', row.get('id')))
            if record_type == 'task' and identity in {move['work_id'] for move in index['product_work_migration']['moves']}:
                continue
            need(identity not in entities, 'Duplicate canonical Linear context identity')
            entities[identity] = (kind, record_type, row)
    observations = snapshot.get('observations')
    need(isinstance(observations, list) and 0 < len(observations) <= 1000, 'Linear observation list is empty or exceeds bound')
    seen, remote_ids = set(), set()
    allowed = {'canonical_id', 'kind', 'record_type', 'project_ref', 'goal_ref', 'source_hash', 'remote_id',
               'assignee_id', 'state_id', 'state_type', 'lead_id', 'member_ids', 'updated_at', 'observed_at',
               'selection', 'source_fields', 'goal_acceptance', 'lab_claim_granted', 'url'}
    for observation in observations:
        need(isinstance(observation, dict) and set(observation) <= allowed, 'Unexpected Linear observation fields')
        identity = observation.get('canonical_id')
        need(identity in entities and identity not in seen, 'Unknown or duplicate canonical Linear observation')
        seen.add(identity)
        kind, record_type, row = entities[identity]
        need(observation.get('kind') == kind and observation.get('record_type') == record_type,
             'Linear observation kind contradicts its canonical identity')
        need(observation.get('project_ref') == row.get('project_ref') and observation.get('goal_ref') == row.get('goal_ref'),
             'Linear observation crosses canonical Project/Goal scope')
        need(observation.get('source_hash') == linear_digest(row), 'Linear entity source hash is stale')
        need(observation.get('goal_acceptance') == 'not-established' and observation.get('lab_claim_granted') is False,
             'Linear status cannot assert Goal acceptance or a Lab claim')
        for key in ('remote_id', 'assignee_id', 'state_id', 'lead_id'):
            value = observation.get(key)
            need((value is None and key != 'remote_id') or (isinstance(value, str) and str(uuid.UUID(value)) == value),
                 'Invalid Linear entity/member UUID')
        need(observation['remote_id'] not in remote_ids, 'Linear entity is bound to multiple canonical identities')
        remote_ids.add(observation['remote_id'])
        members = observation.get('member_ids', [])
        need(isinstance(members, list) and len(members) <= 1000, 'Invalid Project membership observation')
        for value in members:
            need(isinstance(value, str) and str(uuid.UUID(value)) == value, 'Invalid Project member UUID')
        need(len(members) == len(set(members)), 'Duplicate Project membership observation')
        need(kind == 'project' or (not members and observation.get('lead_id') is None), 'Membership is only observed on Projects')
        need(observation.get('selection') in {'unassigned', 'observed', 'selection-needs-review', 'contribution-observed'},
             'Unknown Linear selection observation')
        need(observation.get('source_fields') in {'unchanged', 'conflict-needs-review'}, 'Unknown Linear source-field observation')
        for key in ('state_type', 'updated_at', 'url'):
            value = observation.get(key)
            need(value is None or (isinstance(value, str) and len(value) <= 2048), 'Invalid Linear observation metadata')
        if observation.get('url') is not None:
            check_linear_url(observation['url'], snapshot['workspace'], kind)
        row_stamp = observed_time(observation.get('observed_at'), clock)
        need(row_stamp <= stamp + dt.timedelta(seconds=300), 'Observation is newer than its pull snapshot')
    return snapshot


def import_linear(snapshot_path, source_root, workspace_id, team_id):
    pointer, index = retained()
    need(construct(source_root)[0] == pointer['source_cut'], 'Canonical repository changed; refresh before importing Linear observations')
    need(snapshot_path.is_file() and not snapshot_path.is_symlink(), 'Linear snapshot file is unavailable or symlinked')
    need(snapshot_path.stat().st_size <= LINEAR_SNAPSHOT_LIMIT, 'Linear observation snapshot exceeds bound')
    raw = snapshot_path.read_bytes()
    snapshot = linear_snapshot(raw, index, workspace_id, team_id)
    digest = sha(raw)
    ref = f'work/linear/snapshots/{digest}.json'
    write(HOME / ref, raw, immutable=True)
    overlay = {'schema_version': 'ea.lab-linear-context-pointer/v1', 'workspace_ref': index['workspace_ref'],
               'product_ref': index['product_ref'], 'source_cut': index['source_cut'], 'workspace_id': workspace_id,
               'team_id': team_id, 'snapshot_ref': ref, 'snapshot_sha256': digest, 'observed_at': snapshot['observed_at'],
               'authority_effect': 'none', 'goal_acceptance': 'not-established', 'lab_claim_granted': False}
    write(HOME / 'authority/LINEAR-CONTEXT.json', encoded(overlay))
    return {'status': 'observed', 'observations': len(snapshot['observations']), 'source_cut': index['source_cut'],
            'snapshot_sha256': digest, 'authority_effect': 'none', 'goal_acceptance': 'not-established', 'lab_claim_granted': False}


def retained_linear(index, identities):
    pointer = read_json(HOME / 'authority/LINEAR-CONTEXT.json')
    need(pointer.get('workspace_ref') == index['workspace_ref'] and pointer.get('product_ref') == index['product_ref']
         and pointer.get('source_cut') == index['source_cut'], 'Linear observation context is stale or targets another Product')
    digest = pointer.get('snapshot_sha256', '')
    need(len(digest) == 64 and all(c in '0123456789abcdef' for c in digest), 'Invalid Linear snapshot identity')
    need(pointer.get('snapshot_ref') == f'work/linear/snapshots/{digest}.json', 'Linear snapshot escaped its retained context')
    path = HOME / pointer['snapshot_ref']
    need(not path.is_symlink() and path.resolve().is_relative_to(HOME.resolve()), 'Linear snapshot escaped its hosted home')
    raw = path.read_bytes()
    need(sha(raw) == digest, 'Retained Linear snapshot bytes changed')
    snapshot = linear_snapshot(raw, index, pointer.get('workspace_id'), pointer.get('team_id'))
    return {'kind': 'linear-collaboration-observations', 'workspace': snapshot['workspace'], 'team_id': snapshot['team_id'],
            'observed_at': snapshot['observed_at'], 'max_age_hours': 24, 'snapshot_sha256': digest,
            'items': {row['canonical_id']: row for row in snapshot['observations'] if row['canonical_id'] in identities},
            'authority_effect': 'none', 'goal_acceptance': 'not-established', 'lab_claim_granted': False}


def work_identity(kind, row):
    # The task's work_ref is a repository pathname. Flow bindings use a Work ID.
    return row['work_ref'] if kind == 'bindings' else row.get('id', row.get('project_id'))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    refresh_parser = sub.add_parser('refresh')
    refresh_parser.add_argument('--source-root', type=Path, required=True)
    validate_parser = sub.add_parser('validate')
    validate_parser.add_argument('--source-root', type=Path)
    linear = sub.add_parser('observe-linear', help='Import a source-bound Linear pull snapshot as separate collaboration state')
    linear.add_argument('--snapshot', type=Path, required=True)
    linear.add_argument('--source-root', type=Path, required=True)
    linear.add_argument('--workspace-id', required=True)
    linear.add_argument('--team-id', required=True)
    listing = sub.add_parser('list')
    listing.add_argument('--kind', choices=['projects', 'goals', 'tasks', 'product-work', 'capabilities', 'experiences', 'journeys', 'bindings'], default='tasks')
    listing.add_argument('--project')
    listing.add_argument('--goal')
    listing.add_argument('--journey', help='Filter tasks or bindings by an exact journey identifier')
    listing.add_argument('--ready', action='store_true')
    listing.add_argument('--operational', action='store_true')
    show = sub.add_parser('show')
    show.add_argument('identity')
    show.add_argument('--operational', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.command == 'refresh':
            result = refresh(args.source_root)
        elif args.command == 'observe-linear':
            result = import_linear(args.snapshot, args.source_root, args.workspace_id, args.team_id)
        else:
            pointer, index = retained()
            if args.command == 'validate':
                if args.source_root:
                    cut, _, _, _ = construct(args.source_root)
                    need(cut == pointer['source_cut'], 'Canonical repository changed; refresh the Lab planning context')
                result = summary(index, 'verified')
                result['canonical_source_freshness'] = 'verified' if args.source_root else 'not-rechecked'
            elif args.command == 'list':
                values = index['flow_bindings']['bindings'] if args.kind == 'bindings' else index['product_work_candidates'] if args.kind == 'product-work' else index[args.kind]
                selected_work = None
                if args.journey is not None:
                    need(args.kind in {'tasks', 'bindings'}, '--journey only applies to tasks or bindings')
                    flow = index['flow_bindings']
                    related = flow['journey_work_refs'].get(args.journey)
                    candidate = flow.get('candidate_journey_work_refs', {}).get(args.journey)
                    need(related is not None or candidate is not None, 'Unknown journey: ' + args.journey)
                    selected_work = candidate or flow.get('journey_pickup_work_refs', {}).get(args.journey)
                    identities = set(related) if related is not None else {candidate}
                    values = [x for x in values if work_identity(args.kind, x) in identities]
                if args.project:
                    values = [x for x in values if x.get('project_ref', x.get('project_id')) == args.project]
                if args.goal:
                    values = [x for x in values if args.goal in x.get('goal_refs', [x.get('id')])]
                if args.ready:
                    need(args.kind == 'tasks', '--ready only applies to tasks')
                    values = [x for x in values if ready(x)]
                result = {'kind': args.kind, 'count': len(values), 'items': values, 'source_cut': index['source_cut'], 'authority_effect': 'none'}
                if args.journey is not None:
                    result['journey_ref'] = args.journey
                    result['pickup_work_ref'] = selected_work if any(work_identity(args.kind, x) == selected_work for x in values) else None
                if args.operational:
                    result['operational'] = retained_linear(index, {work_identity(args.kind, x) for x in values})
            else:
                matches = ([('product', index['product'])] if args.identity in {index['product_ref'], index['product_source_identity']} else [])
                matches += [(kind, row) for kind in ('projects', 'goals', 'tasks', 'product_work_candidates', 'capabilities', 'experiences', 'journeys') for row in index[kind]
                           if args.identity in {row.get('id'), row.get('work_id'), row.get('project_id'), row.get('node_id'), row.get('source_id'), row.get('source_identity')}]
                need(len(matches) == 1, 'Identity is unknown or ambiguous')
                kind, item = matches[0]
                result = {'kind': kind, 'item': item, 'source_cut': index['source_cut'], 'authority_effect': 'none'}
                if kind == 'tasks':
                    base = HOME / 'source-cuts' / index['source_cut'] / 'files'
                    result['work_record'] = read_json(base / item['work_ref'])
                    result['contract'] = read_json(base / item['contract_ref'])
                    result['flow_binding'] = next(b for b in index['flow_bindings']['bindings'] if b['work_ref'] == item['id'])
                if kind in {'product', 'projects', 'goals', 'capabilities', 'experiences', 'journeys'}:
                    identity = item.get('id', item.get('project_id'))
                    key = {'product': None, 'projects': 'project_ref', 'goals': 'goal_refs',
                           'capabilities': 'capability_relevance_refs', 'experiences': 'experience_family_refs',
                           'journeys': 'journey_refs'}[kind]
                    result['related_work_refs'] = sorted(b['work_ref'] for b in index['flow_bindings']['bindings']
                        if key is None or (identity in b[key] if isinstance(b[key], list) else b[key] == identity))
                if kind == 'journeys':
                    pickup = index['flow_bindings'].get('journey_pickup_work_refs', {}).get(item['id'])
                    result['pickup_work_ref'] = pickup
                    result['goal_refs'] = next((task['goal_refs'] for task in index['tasks'] if task['id'] == pickup), [])
                if args.operational:
                    referenced = set(result.get('related_work_refs', [])) | {work_identity(kind, item)}
                    result['operational'] = retained_linear(index, referenced)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (Refused, OSError, ValueError, KeyError, jsonschema.ValidationError) as exc:
        print(json.dumps({'status': 'refused', 'reason': str(exc), 'authority_effect': 'none'}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
