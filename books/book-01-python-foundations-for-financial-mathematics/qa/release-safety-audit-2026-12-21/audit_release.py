"""Scoped source inventory/compile, credential-pattern and link-target scan."""
import ast
import collections
import hashlib
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

root=Path(sys.argv[1]).resolve()
repo=Path(sys.argv[2]).resolve()
rev=sys.argv[3]
book=root.relative_to(repo).as_posix()
tree=set(subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","--name-only",rev],text=True).splitlines())
# Verify checked-out bytes before treating them as source; precisely declared
# correction paths are separately hashed and never represented as pinned originals.
allowed={"README.md","chapter-01/1.10-working-with-financial-inputs-and-outputs.md",
         "chapter-03/3.05-default-and-keyword-arguments.md","chapter-19/19.02-csv-and-text-data.md"}
expected={p[len(book)+1:] for p in tree if p.startswith(book+"/") and not p.startswith(book+"/qa/")}
files={p.relative_to(root).as_posix():p for p in root.rglob("*") if p.is_file() and "qa" not in p.relative_to(root).parts}
assert set(files)==expected,(len(files),len(expected))
# Match selected common credential shapes and literal strings; never print matched values.
secret=re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|https?://[^\s/]+:[^\s/@]+@')
key_assignment=re.compile(r'(?im)\b(?:password|api_key|access_token|secret_key|client_secret)\s*=\s*["\x27][^"\x27\n]{4,}["\x27]')
fences=re.compile(r'^(```|~~~)python[^\n]*\n(.*?)^\1\s*$',re.M|re.S)
all_fences=re.compile(r'^(```|~~~)[^\n]*\n.*?^\1\s*$',re.M|re.S)
refs=re.compile(r'^#{1,4} .*([Rr]eferences|[Ss]ources|[Ff]urther [Rr]eading)',re.M)
selected={"eval","exec","os.system","pickle.load","pickle.loads","yaml.load","requests.get","requests.post","urllib.request.urlopen","shutil.rmtree"}
inventory=[]; candidates=[]; unresolved=[]; syntax=[]; ref_missing=[]; secret_candidates=[]; total_blocks=0; links=0; refs_count=0; sections=0
for rel,p in sorted(files.items()):
 raw=p.read_bytes()
 actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
 pin=subprocess.check_output(["git","-C",str(repo),"rev-parse",f"{rev}:{book}/{rel}"],text=True).strip()
 assert actual==pin or rel in allowed,rel
 s=raw.decode("utf-8")
 inventory.append({"path":rel,"pinned_blob":pin,"reviewed_blob":actual,"changed":actual!=pin})
 if secret.search(s) or key_assignment.search(s):secret_candidates.append(rel)
 if re.match(r'^\d+\.\d+-',p.name) and p.parent.name.startswith('chapter-') and 'solutions-and-reference' not in p.name:
    sections+=1
    if refs.search(s) or p.name in ("6.17-exercises-and-applied-problems.md","7.18-exercises-and-applied-problems.md"):refs_count+=1
    else:ref_missing.append(rel)
 for m in fences.finditer(s):
    total_blocks+=1
    body=m.group(2)
    try:tree_ast=ast.parse(body);compile(body,rel,"exec")
    except SyntaxError as e:syntax.append([rel,s[:m.start()].count("\n")+1,e.msg]);continue
    for node in ast.walk(tree_ast):
       if isinstance(node,ast.Call):
          fn=ast.unparse(node.func)
          if fn in selected or fn.startswith("subprocess.") or any(k.arg in ("shell","verify","allow_pickle") and isinstance(k.value,ast.Constant) and k.value.value is (False if k.arg=="verify" else True) for k in node.keywords):
             candidates.append([rel,s[:m.start()].count("\n")+1+node.lineno,fn])
 prose=all_fences.sub("",s)
 for m in re.finditer(r'\]\(([^\s)]+)\)',prose):
    target=m.group(1).strip("<>")
    if target.startswith(("#","http:","https:","mailto:")):continue
    if not target:continue
    links+=1
    path=posixpath.normpath(posixpath.join(book,posixpath.dirname(rel),unquote(target.split("#")[0])))
    if path not in tree and path+"/README.md" not in tree and not any(t.startswith(path+"/") for t in tree):unresolved.append([rel,target])
print(json.dumps({"pin":rev,"reviewed_files":len(inventory),"sections":sections,"reference_heading_or_linked_companion":refs_count,
                  "python_fences_compiled":total_blocks-len(syntax),"syntax_failures":syntax,
                  "credential_pattern_candidate_paths":secret_candidates,"selected_call_candidates":candidates,
                  "relative_link_targets_examined":links,"unresolved_target_candidates":unresolved,
                  "missing_section_reference_candidates":ref_missing,"inventory":inventory},indent=2))
