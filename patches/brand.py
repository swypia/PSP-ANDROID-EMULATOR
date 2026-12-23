"""Swap the engine's name for PSP EMU in on-screen text. Run from the PPSSPP source root.
Copyright headers, licence files and the About & licences page are left alone."""
import glob, re

NAME = re.compile(r'\bPPSSPP\b(?!\.exe)')
STRING = re.compile(r'"(?:[^"\\\n]|\\.)*"')

def rewrite(path, fix):
    text = open(path, encoding='utf-8', newline='').read()
    new = ''.join(fix(line) for line in text.splitlines(True))
    if new != text:
        open(path, 'w', encoding='utf-8', newline='').write(new)

def name(text):
    return NAME.sub('PSP EMU', text.replace('PPSSPP regular/Gold', 'app installs'))

def lang(line):
    return name(line) if '=' in line and not line.startswith('#') else line

def code(line):
    if line.lstrip().startswith(('#', '//')) or 'UserAgent' in line or 'TAG' in line:
        return line
    return STRING.sub(lambda m: m[0] if '://' in m[0] or 'PPSSPP/' in m[0] else name(m[0]), line)

for p in glob.glob('assets/lang/*.ini'):
    rewrite(p, lang)
for p in glob.glob('UI/**/*.cpp', recursive=True):
    if not p.endswith('MiscScreens.cpp'):
        rewrite(p, code)
for p in glob.glob('android/src/**/*.java', recursive=True):
    rewrite(p, code)
rewrite('android/res/values/strings.xml', lambda l: NAME.sub('PSP EMU', l))
