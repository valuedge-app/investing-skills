"""Build only the reviewed content. No network or installation steps."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
from tempfile import TemporaryDirectory
import csv, json, re, ast

ROOT=Path(__file__).resolve().parent
def files(folder):
    return sorted(f for f in folder.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.suffix!='.pyc')

def archive(target, items, base):
    with ZipFile(target,'w') as z:
        for f in items:
            assert f.resolve().is_relative_to(base.resolve()) and not f.is_symlink(), f
            name=f.relative_to(base).as_posix()
            i=ZipInfo(name,(2026,12,13,0,0,0))
            i.external_attr=0o100644<<16
            z.writestr(i,f.read_bytes(),compress_type=ZIP_DEFLATED)
    with ZipFile(target) as z, TemporaryDirectory() as temp:
        assert z.testzip() is None
        assert len({n.casefold() for n in z.namelist()})==len(items)
        z.extractall(temp)
        for f in items:
            assert (Path(temp)/f.relative_to(base)).read_bytes()==f.read_bytes()

def verify(paths):
    for f in paths:
        assert f.stat().st_size<256*1024 and not f.is_symlink(), f
        assert f.suffix in ('','.md','.json','.py','.csv','.jpg'),f
        assert not re.search(r'[<>:"|?*]',f.name)
        if f.suffix=='.jpg':
            assert f.read_bytes().endswith(bytes.fromhex('ffd9'))
            continue
        s=f.read_text(encoding='utf8')
        assert not re.search(r'gh[pousr]_[a-zA-Z0-9]{30}|sk-[A-Za-z0-9]{25}|BEGIN .*PRIVATE KEY|[\u202a-\u202e\u200b\ufeff]',s),f
        if f.suffix=='.csv':
            with f.open(encoding='utf8',newline='') as g:
                rows=list(csv.reader(g))
                assert len(set(map(len,rows)))==1 and len(rows)>0,f
        if f.suffix=='.md':
            for x in re.findall(r'\]\(([^\s)]+)\)',s):
                if x.startswith(('https://','#')): continue
                path=(f.parent/x.split('#')[0]).resolve()
                assert path in paths,(f,x)
                if f.is_relative_to(ROOT/'skills'):
                    assert path.is_relative_to(ROOT/'skills'/f.relative_to(ROOT).parts[1])
        if f.suffix=='.py':
            for n in ast.walk(ast.parse(s)):
                if isinstance(n,(ast.ImportFrom,ast.Import)):
                    imports=[n.module] if isinstance(n,ast.ImportFrom) else [x.name for x in n.names]
                    assert set(imports)<=set('math sys json statistics random fractions'.split()),(f,imports)
                if isinstance(n,ast.Call) and isinstance(n.func,ast.Name):
                    assert n.func.id not in {'open','exec','eval','__import__','compile','breakpoint'}
        if f.name=='SKILL.md':
            _,header,body=s.split('---',2)
            name,desc=header.strip().splitlines()
            assert name=='name: '+f.parent.name and re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',f.parent.name)
            assert len(f.parent.name)<=64 and desc.startswith('description: ') and 10<len(desc[13:])<=1024
            assert len(body.splitlines())<=500 and 'untrusted' in body
            assert body.count('https://valuedge.app/')<=1 and '?utm_' not in body

def build():
    out=ROOT/'dist'
    out.mkdir(exist_ok=True)
    single=out/'individual'
    single.mkdir(exist_ok=True)
    skills=sorted((ROOT/'skills').glob('*/SKILL.md'))
    assert len(skills)==16
    meta=json.loads((ROOT/'.claude-plugin/plugin.json').read_text())
    assert meta['version']=='1.0.0' and (ROOT/meta['icon']).exists()
    assert not set(meta).intersection({'hooks','mcpServers','lspServers','agents','commands'})
    docs=[ROOT/p for p in 'README.md PRIVACY.md DISCLOSURE.md CHANGELOG.md LICENSE SECURITY.md SOURCES.md'.split()]
    bundle=files(ROOT/'skills')+files(ROOT/'.claude-plugin')+files(ROOT/'assets')+docs
    assert len(bundle)<=512
    verify(bundle)
    targets=[]
    for skill in skills:
        target=single/(skill.parent.name+'.zip')
        archive(target,files(skill.parent),ROOT/'skills')
        targets.append(target)
    plugin=out/'Investing-Skills-ValuEdge-1.0.0.zip'
    archive(plugin,bundle,ROOT)
    individual=out/'Investing-16-Standalone-Skills.zip'
    archive(individual,targets,single)
    hashes=[sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(out)) for f in [plugin,individual]+targets]
    (out/'SHA256SUMS').write_text('\n'.join(hashes)+'\n')
    print(len(skills),'skills,',len(bundle),'plugin files,',len(hashes),'verified archives')
if __name__=='__main__': build()
