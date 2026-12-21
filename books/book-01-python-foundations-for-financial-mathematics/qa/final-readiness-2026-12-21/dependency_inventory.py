"""Inventory active local distribution requirements; not an advisory scan.
Optional extras and uninstalled platforms/tools are not resolved by this script.
"""
import json, platform, subprocess, sys
from importlib.metadata import distribution, PackageNotFoundError
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name
from packaging.markers import default_environment
from pathlib import Path
roots=['numpy','pandas','matplotlib','scipy','openpyxl','tzdata','pip','setuptools'];optional=['jupyterlab','mypy','defusedxml'];pending=list(roots);nodes={};missing=[];incompatible=[];env=default_environment();env['extra']=''
while pending:
 name=canonicalize_name(pending.pop())
 if name in nodes:continue
 try:d=distribution(name)
 except PackageNotFoundError:missing.append(name);nodes[name]={'installed':False};continue
 active=[];inactive=[]
 for text in d.requires or []:
  req=Requirement(text)
  if req.marker and not req.marker.evaluate(env):inactive.append(text);continue
  child=canonicalize_name(req.name);pending.append(child)
  try:version=distribution(child).version
  except PackageNotFoundError:version=None
  ok=bool(version is not None and (not req.specifier or req.specifier.contains(version,prereleases=True)))
  active.append(dict(requirement=text,name=child,version=version,satisfied=ok))
  if not ok:incompatible.append([name,text,version])
 nodes[name]=dict(installed=True,version=d.version,active_requirements=active,inactive_requirements=inactive)
opt={}
for name in optional:
 try:opt[name]=distribution(name).version
 except PackageNotFoundError:opt[name]=None
p=subprocess.run([sys.executable,'-m','pip','check'],capture_output=True,text=True)
record=dict(python=sys.version,platform=platform.platform(),roots=roots,installed_closure=nodes,missing=missing,incompatible=incompatible,optional_tools=opt,pip_check=dict(returncode=p.returncode,output=p.stdout+p.stderr),scope='active installed core dependency requirements only; extras not expanded, no advisory scan')
Path(sys.argv[1]).write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
print('ROOTS',len(roots),'NODES',len(nodes),'ACTIVE EDGES',sum(len(n.get('active_requirements',[])) for n in nodes.values()),'MISSING',missing,'INCOMPATIBLE',incompatible,'OPTIONAL',opt,'PIP CHECK',p.returncode)
for n,d in sorted(nodes.items()):print(n,d.get('version'))
sys.exit(bool(missing or incompatible or p.returncode))
