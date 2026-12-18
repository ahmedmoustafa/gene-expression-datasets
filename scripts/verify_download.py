"""Verify a downloaded archive against the published digest, then each ZIP member."""
import hashlib
from pathlib import Path
import sys
from zipfile import ZipFile

if len(sys.argv)!=3:
    sys.exit("Usage: python3 verify_download.py STUDY.zip checksums.sha256")
archive,manifest=map(Path,sys.argv[1:])
expected={name:h for h,name in (line.split() for line in manifest.read_text().splitlines())}
if hashlib.sha256(archive.read_bytes()).hexdigest()!=expected.get(archive.name):
    sys.exit("Missing or incorrect archive digest: "+archive.name)
prefix=archive.stem+"/"
with ZipFile(archive) as z:
    inner=prefix+"checksums.sha256"
    names=[inner]
    for row in z.read(inner).decode().splitlines():
        h,name=row.split()
        path=prefix+name
        if hashlib.sha256(z.read(path)).hexdigest()!=h:
            sys.exit("Invalid member: "+path)
        names.append(path)
    if len(names)!=7 or sorted(names)!=sorted(z.namelist()):
        sys.exit("Unexpected archive members")
print(archive.name,"verified with all six payload files")
