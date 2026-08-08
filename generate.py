import os
import uuid

wiki_dir = '/home/hyperpolymath/developer/meta-repos/gossamer.wiki'

# Generate UUIDs
uuids = {name: str(uuid.uuid4()) for name in [
    'Home', 'Getting-Started', 'Installation', 'Core-Concepts', 'Usage-Guide', 
    'Ecosystem', 'Troubleshooting', 'Glossary', 
    'Architecture', 'Verification', 'Mathematical-Contract', 'Contributing', 
    'Debt-and-Roadmap', 'API-Internals', 'Publishing', '_Sidebar'
]}

user_guidance = [
    ('Home', 10),
    ('Getting-Started', 20),
    ('Installation', 30),
    ('Core-Concepts', 40),
    ('Usage-Guide', 50),
    ('Ecosystem', 60),
    ('Troubleshooting', 70),
    ('Glossary', 80),
]

dev_guidance = [
    ('Architecture', 10),
    ('Verification', 20),
    ('Mathematical-Contract', 30),
    ('Contributing', 40),
    ('Debt-and-Roadmap', 50),
    ('API-Internals', 60),
    ('Publishing', 70),
]

def generate_header(name, parent_name, position):
    uid = uuids[name]
    header = f'<!-- berrywiki\nid: {uid}\n'
    if parent_name:
        header += f'parent: {uuids[parent_name]}\n'
    header += f'position: {position}\nkind: page\n-->\n\n'
    return header

def write_page(name, content_title, parent_name, position):
    path = os.path.join(wiki_dir, f'{name}.md')
    with open(path, 'w') as f:
        f.write(generate_header(name, parent_name, position))
        f.write(f'# {content_title}\n\n')
        f.write('Gossamer wraps your web frontend in a native window — like Tauri or Electron — but the compiler proves your app handles every resource correctly.\n\n' * 5)

for name, pos in user_guidance:
    parent = None if name == 'Home' else 'Home'
    write_page(name, name.replace('-', ' '), parent, pos)

for name, pos in dev_guidance:
    parent = None if name == 'Architecture' else 'Architecture'
    write_page(name, name.replace('-', ' '), parent, pos)

path = os.path.join(wiki_dir, '_Sidebar.md')
with open(path, 'w') as f:
    f.write('<!-- berrywiki\nid: ' + uuids['_Sidebar'] + '\nposition: 99\nkind: page\n-->\n\n')
    f.write('# Sidebar\n\n* [Home](Home)\n* [Architecture](Architecture)\n')

print('Generated.')
