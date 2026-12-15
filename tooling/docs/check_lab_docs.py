#!/usr/bin/env python3
"""Check the Lab's GitHub reading paths and imported edition, using the standard library."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
DOCS = Path('docs/lab')
ENTRY_POINTS = (
    'README.md', 'docs/README.md', 'product/README.md', 'product/lab/README.md',
    'product/lab/THESIS.md', 'workspaces/products/README.md',
)
# Match the triple and quadruple backtick fences emitted by the website importer.
FENCE = re.compile(r'^(`{3,}|~{3,})[^`\n]*\n.*?^\1[ \t]*$', re.M | re.S)
LINK = re.compile(r'\]\(([^)\n]+)\)')
HEADING = re.compile(r'^#{1,6} (.+)$', re.M)


def git_paths(*args):
    raw = subprocess.check_output(['git', 'ls-files', '-z', *args], cwd=ROOT)
    return {Path(p.decode()) for p in raw.split(b'\0') if p}


@lru_cache(maxsize=None)
def prose(path):
    # Keep the original line numbers for diagnostics.
    return FENCE.sub(lambda m: '\n' * m[0].count('\n'), (ROOT / path).read_text(encoding='utf-8'))


@lru_cache(maxsize=None)
def anchors(path):
    text = prose(path)
    ids = set(re.findall(r'<a (?:id|name)="([^"]+)"', text))
    for title in HEADING.findall(text):
        slug = re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')
        ids.add(slug)
    return ids


def check_pages(pages, available, errors):
    links = 0
    for page in sorted(pages):
        if not (ROOT / page).is_file():
            errors.append(f'Missing page {page}')
            continue
        text = prose(page)
        if re.search(r'^`{3,}', text, re.M):
            errors.append(f'{page} contains a malformed code fence')
        if len(re.findall(r'^# .+', text, re.M)) != 1:
            errors.append(f'{page} needs one top-level heading')
        for number, line in enumerate(text.splitlines(), 1):
            for raw in LINK.findall(line):
                link = urlsplit(raw)
                if link.scheme in ('http', 'https', 'mailto'):
                    continue
                links += 1
                source = f'{page}:{number} -> {raw}'
                target = page.parent / unquote(link.path) if link.path else page
                try:
                    path = (ROOT / target).resolve().relative_to(ROOT)
                except ValueError:
                    errors.append(f'Outside the repository at {source}')
                    continue
                if path not in available or not (ROOT / path).exists():
                    errors.append(f'Missing from the checkout or Git at {source}')
                elif link.fragment and path.suffix == '.md' and unquote(link.fragment) not in anchors(path):
                    errors.append(f'Missing anchor at {source}')
    return links


def main():
    tracked = git_paths()
    # Include newly authored reader pages before staging. Ignore unrelated local
    # files such as temporary runtime logs that won't exist in a GitHub checkout.
    new_docs = git_paths('--others', '--exclude-standard', '--', str(DOCS), *ENTRY_POINTS)
    available = tracked | new_docs
    pages = {Path(p) for p in ENTRY_POINTS}
    pages.update(p for p in available if p.is_relative_to(DOCS) and p.suffix == '.md')
    manifest = json.loads((ROOT / DOCS / 'IMPORT-MANIFEST.json').read_text(encoding='utf-8'))
    errors = []
    for group, name, digest in [('pages', 'output', 'output_sha256'), ('assets', 'path', 'sha256')]:
        for record in manifest[group]:
            path = DOCS / record[name]
            if group == 'assets':
                # Frozen copies are evidence. Internal links use their original layout.
                pages.discard(path)
            if path not in available or not (ROOT / path).is_file():
                errors.append(f'Missing imported file {path}')
            elif hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != record[digest]:
                errors.append(f'Import hash mismatch for {path}')
    for page in pages:
        if page not in available:
            errors.append(f'Unavailable in Git: {page}')
    for path in tuple(available):
        available.update(path.parents)
    links = check_pages(pages, available, errors)
    print(f'Checked {len(pages)} pages, {links} local references, '
          f'{len(manifest["pages"])} imported pages and {len(manifest["assets"])} captured assets.')
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
