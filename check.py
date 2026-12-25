import json
from pathlib import Path
from xml.etree import ElementTree
root = Path(__file__).resolve().parent
manifest = json.loads((root/'plugin.json').read_text())
ui = manifest['extensions']['com.openai']['interface']
assert all(0 < len(ui[key]) <= 30 for key in ('displayName','shortDescription'))
assert all(len(prompt) <= 128 for prompt in ui['defaultPrompt'])
for key in ('logo','composerIcon'):
    svg = ElementTree.parse(root/ui[key]).getroot()
    assert int(svg.get('width')) == int(svg.get('height')) >= 48
name = manifest['name']
assert ('name: '+name) in (root/'skills'/name/'SKILL.md').read_text().splitlines()
print('Local package checks passed')
