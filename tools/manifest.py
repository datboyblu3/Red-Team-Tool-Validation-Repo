import hashlib, json, sys
from pathlib import Path

def manifest(directory):
    root=Path(directory)
    if root.is_symlink() or not root.is_dir(): raise ValueError('Use a real directory')
    result=[]
    for p in sorted(root.rglob('*')):
        if p.is_symlink(): raise ValueError(f'Symlink refused: {p}')
        if p.is_dir(): continue
        if not p.is_file(): raise ValueError(f'Not a regular file: {p}')
        h=hashlib.sha256(); size=0
        with p.open('rb') as f:
            for block in iter(lambda:f.read(1024*1024),b''):
                h.update(block); size+=len(block)
        result.append({'path':p.relative_to(root).as_posix(),'bytes':size,'sha256':h.hexdigest()})
    return result

if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit('Usage: manifest.py DIRECTORY')
    print(json.dumps(manifest(sys.argv[1]),indent=2))
