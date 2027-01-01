#!/usr/bin/env python3
"""RLT-HA-001A native-only replay. Linux, non-root, isolated memory-limited cgroup."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time

BASE = "ee4b1374390ea66988f0f8821793f05d5fcaeb3a"
TREE = "15ea1fe60a3c1ea7aef7242acfb8d9f690e36929"
PDF = "112b145a95a62daefb8275851cac9ab6430004cfc8f751a33a8d981fd7ad68c3"
TOOLCHAIN = "leanprover/lean4:v4.36.0"
LEAN_COMMIT = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
G = 1024**3
PINS = {
    "AGENTS.md": "b53d85bcc16eef9ba5784dd4ac1ec8728f925c6a",
    "docs/scope-decisions.csv": "1505e3294fc140a543697dec65fa299392a7cb04",
    "docs/reviews.md": "850b8c88b828a3c8bb921691bf9400e219156570",
    "docs/correspondence.md": "7d16b9244bdcc2ff17ec42b20275a7690574890c",
    "lake-manifest.json": "e0c5c8ff72da61252152705c58c484a261a5dae5",
    "lean-toolchain": "00f848359b1cdaf7c12cd6b7acc5b4364752e154",
    "lakefile.toml": "d8e9217b5acb6ad102e8e7a7908058a795ed4a83",
    "catalog/items.csv": "cd34c496df8cac0429cb90a440cdee77d3a98150",
    "catalog/edges.csv": "59957187d71d66e0c6ab0dbe731b35250468f31f",
    "metadata/2.3.1.7.json": "373c8eb72e0a9ecf39990d67dc04914c6b3ca404",
    "HASpec/Ch02/S03/S01/I007.lean": "feffcdf947e0ff2d86e31e11ce18b93c8af7fb25",
    "HABook/Ch02/S03/S01/I007.lean": "0fd0917b8505cdff8493d2d9d052649b93d1c9db",
    "HigherAlgebra/Operad/PointedOperadTensorUnit.lean": "509ef298227a115f5cbc97766fca444bf81d335d",
}
SPEC = "HASpec.pointedOperadTensorUnit"
BOOK = "HABook.pointedOperadTensorUnit"
OP = "HigherAlgebra.Operad."
IMPL = OP + "simplicialGeometricWeakEquivalences_precomp_pointedUnit"
NAMES = [SPEC, BOOK, IMPL] + [OP + n for n in (
    "isInfinityOperad_pointZero", "nonempty_hom_pointedLeft_zero",
    "nonempty_hom_pointedRight_zero", "isEmpty_hom_pointedPreoperad_zero",
    "isEmpty_hom_pointedSquare_zero", "not_weak_pointedLeftIncl_zero",
    "not_weak_pointedRightIncl_zero")]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}

def require(ok, why):
    if not ok:
        raise RuntimeError(why)

def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1024*1024), b""):
            h.update(b)
    return h.hexdigest()

def blob(path):
    b = Path(path).read_bytes()
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()

def capture(*cmd, cwd=None):
    return subprocess.check_output(cmd, cwd=cwd, text=True, timeout=60).strip()

def allocated_bytes(root):
    """Poll allocated blocks, tolerate only entries that vanish during enumeration."""
    root = Path(root)
    initial = root.lstat()
    dev = initial.st_dev
    stack = [root]
    links = set()
    total = missing = 0
    while stack:
        path = stack.pop()
        try:
            st = path.lstat()
        except FileNotFoundError:
            if path == root:
                raise
            missing += 1
            continue
        require(st.st_dev == dev, "unexpected filesystem inside workspace")
        if st.st_nlink > 1 and not stat.S_ISDIR(st.st_mode):
            key = (st.st_dev, st.st_ino)
            if key in links:
                continue
            links.add(key)
        total += st.st_blocks * 512
        if stat.S_ISDIR(st.st_mode):
            try:
                with os.scandir(path) as children:
                    stack.extend(Path(x.path) for x in children)
            except FileNotFoundError:
                if path == root:
                    raise
                missing += 1
    return total, missing

def cgroup():
    lines = Path("/proc/self/cgroup").read_text().splitlines()
    rel = next((x.split(":", 2)[2] for x in lines if x.startswith("0::")), None)
    require(rel is not None, "cgroup v2 required for hard aggregate memory limit")
    root = Path("/sys/fs/cgroup")
    p = root / rel.lstrip("/")
    require(p.is_dir(), "cannot locate own cgroup")
    limits = []
    q = p
    while True:
        f = q / "memory.max"
        if f.exists():
            v = f.read_text().strip()
            if v != "max":
                limits.append(int(v))
        if q == root:
            break
        q = q.parent
    require(limits and min(limits) <= 8*G, "8 GiB cgroup memory.max not enforced")
    return p, min(limits)

def main():
    require(len(sys.argv) == 2, "usage: native-replay.py /absolute/path/Higher-Algebra.pdf")
    require(os.getuid() != 0, "run as non-root")
    os.umask(0o077)
    pdf = Path(sys.argv[1]).resolve(strict=True)
    home = Path.home()
    w = Path(tempfile.mkdtemp(prefix="rlt-ha-001a-vps.", dir=home))
    e = w / "evidence"
    e.mkdir()
    print("WORKSPACE=" + str(w), flush=True)
    start = time.monotonic()
    status = "INCOMPLETE"
    r = w / "book"
    env = os.environ
    for k in ("LEAN_PATH", "LEAN_SYSROOT", "LEAN_SRC_PATH", "LAKE_HOME", "LEAN_GITHASH"):
        env.pop(k, None)
    p = home / ".elan/toolchains/leanprover--lean4---v4.36.0"
    env["PATH"] = f"{p}/bin:{home}/.elan/bin:/usr/local/bin:/usr/bin:/bin"
    env["ELAN_TOOLCHAIN"] = TOOLCHAIN
    env["LEAN_SYSROOT"] = str(p)
    env["LEAN_NUM_THREADS"] = "2"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["MATHLIB_NO_CACHE_ON_UPDATE"] = "1"
    env["XDG_CACHE_HOME"] = str(w / "cache")
    env["MATHLIB_CACHE_DIR"] = str(w / "cache/mathlib")
    env["TMPDIR"] = str(w / "tmp")
    (w / "tmp").mkdir()
    shutil.copyfile(__file__, e / "native-replay.py")
    def write(name, value):
        (e / name).write_text(value, encoding="utf-8")
    def log(code, rc, note):
        with (e / "exits.tsv").open("a") as f:
            f.write(f"{code}\t{rc}\t{note}\n")
        print(f"{code}: {rc} {note}", flush=True)
    def resources():
        free = shutil.disk_usage(w).free
        used, missing = allocated_bytes(w)
        with (e / "resources.tsv").open("a") as f:
            f.write(f"{time.monotonic()-start:.1f}\t{used}\t{free}\t{missing}\n")
        require(free >= 15*G, "disk reserve below 15 GiB")
        require(used <= 20*G, "scratch allocation above 20 GiB")
        require(time.monotonic()-start < 5400, "90 minute total budget exhausted")
    def run(name, args, cwd=w):
        resources()
        deadline = min(time.monotonic()+1800, start+5400)
        write(name+".command.json", json.dumps({"cwd":str(cwd),"argv":list(map(str,args))}, indent=2)+"\n")
        print("RUN " + name, flush=True)
        with (e / (name+".log")).open("wb") as out:
            child = subprocess.Popen(list(map(str,args)), cwd=cwd, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
            note = "completed"
            try:
                while child.poll() is None:
                    require(time.monotonic() < deadline, "command/total timeout")
                    resources()
                    try:
                        child.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        pass
            except BaseException as ex:
                note = str(ex).replace("\n", " ")
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait()
                log(name, child.returncode, note)
                raise
            log(name, child.returncode, note)
            require(child.returncode == 0, name + " returned " + str(child.returncode))
        resources()
    try:
        group, limit = cgroup()
        write("cgroup.txt", f"{group}\nEffective memory.max no greater than {limit} bytes\n")
        require(shutil.disk_usage(w).free >= 35*G, "initial free disk below 35 GiB")
        write("environment.txt", capture("date","-u")+"\n"+capture("uname","-a")+"\n"+capture("df","-h",str(w))+"\n"+capture("free","-h")+"\n")
        write("tools.txt", capture("git","--version")+"\n"+sys.version+"\n")
        for cmd in ("pdftotext", "git", "lean", "lake"):
            require(shutil.which(cmd), "missing command: " + cmd)
        require(sha(pdf) == PDF, "local PDF SHA-256 differs")
        write("pdf.sha256", PDF+"  "+str(pdf)+"\n")
        for page, n in [("edition",1), ("page245",245)]:
            run("pdf-"+page, ["pdftotext","-f",str(n),"-l",str(n),"-layout",pdf,e/(page+".txt")])
        require(re.search(r"September\s+18,\s+2017", (e/"edition.txt").read_text()), "PDF edition not established")
        page = (e/"page245.txt").read_text()
        lines = [x.strip() for x in page.splitlines() if x.strip()]
        header = "\n".join(lines[:3])
        require(re.search(r"Corollary\s+2\.3\.1\.7", page) and
                re.search(r"(?:^|\s)245(?:\s|$)", header),
                "printed page/corollary not established automatically")
        run("lean-version", [p/"bin/lean","--version"])
        require(LEAN_COMMIT in (e/"lean-version.log").read_text() and "4.36.0" in (e/"lean-version.log").read_text(), "unexpected Lean binary identity")
        run("lake-version", [p/"bin/lake","--version"])
        write("toolchain.sha256", "".join(sha(p/"bin"/n)+"  "+str(p/"bin"/n)+"\n" for n in ("lean","lake","leanexport")))
        run("git-init", ["git","init",str(r)])
        run("git-fetch", ["git","fetch","--depth=1","https://github.com/thinkthoughts/higher-algebra.git",BASE],r)
        run("git-checkout", ["git","checkout","--detach",BASE],r)
        require(capture("git","rev-parse","HEAD",cwd=r)==BASE, "HA HEAD mismatch")
        require(capture("git","rev-parse","HEAD^{tree}",cwd=r)==TREE, "HA tree mismatch")
        for path, expected in PINS.items():
            require(blob(r/path)==expected, "blob mismatch: "+path)
        write("git-pins.json",json.dumps({"commit":BASE,"tree":TREE,"blobs":PINS},indent=2)+"\n")
        require((r/"lean-toolchain").read_text().strip()==TOOLCHAIN,"toolchain file mismatch")
        metadata=json.loads((r/"metadata/2.3.1.7.json").read_text())
        require((metadata["spec"],metadata["proof"],metadata["implementation"],metadata["mode"])==(SPEC,BOOK,IMPL,"derived"),"metadata mismatch")
        with (r/"catalog/items.csv").open() as f:
            rows=[row for row in csv.DictReader(f) if row["ref"]=="2.3.1.7"]
        require(len(rows)==1,"catalog reference not unique")
        write("catalog-row.json",json.dumps(rows,indent=2)+"\n")
        lock_sha=sha(r/"lake-manifest.json")
        lock=json.loads((r/"lake-manifest.json").read_text())
        require(len(lock["packages"])==11,"unexpected locked package count")
        # Use the usual locked Mathlib cache only. No HTT or HA build archive.
        run("resolve-locked-packages", ["lake","env","true"],r)
        def dep_check():
            require(sha(r/"lake-manifest.json")==lock_sha,"lock changed")
            seen = {}
            for package in lock["packages"]:
                q=r/lock["packagesDir"]/package["name"].strip("«»")
                actual=capture("git","rev-parse","HEAD",cwd=q)
                require(actual==package["rev"], "dependency pin mismatch: "+str(q))
                require(not capture("git","status","--porcelain","--untracked-files=no",cwd=q),"tracked dependency changes: "+str(q))
                seen[package["name"]]=actual
            write("dependency-pins.json",json.dumps(seen,indent=2)+"\n")
        dep_check()
        run("mathlib-cache", ["lake","exe","cache","get"],r)
        dep_check()
        run("native-build", ["lake","--wfail","--rehash","build","+HABook.Ch02.S03.S01.I007"],r)
        fixture = r"""import Lean
import HABook.Ch02.S03.S01.I007
import HigherAlgebra.Operad.PointedOperadTensorUnit
open Lean Elab Command

run_cmd do
  let env ← getEnv
  let sn := "HASpec.pointedOperadTensorUnit".toName
  let bn := "HABook.pointedOperadTensorUnit".toName
  let iname := "HigherAlgebra.Operad.simplicialGeometricWeakEquivalences_precomp_pointedUnit".toName
  let some (.defnInfo spec) := env.find? sn | throwError "spec not a definition"
  let some (.thmInfo book) := env.find? bn | throwError "book not a theorem"
  let some (.thmInfo impl) := env.find? iname | throwError "provider not a theorem"
  unless spec.type == mkSort .zero do throwError "spec not Prop"
  unless spec.levelParams.length == book.levelParams.length do throwError "universe count mismatch"
  let levels := spec.levelParams.map Level.param
  let actual := (ConstantInfo.thmInfo book).instantiateTypeLevelParams levels
  unless actual.consumeMData == mkConst sn levels do
    throwError "book type differs from named spec"
  unless book.value.getUsedConstants.contains iname do throwError "missing provider occurrence"
  for (n, expected) in [(sn, "HASpec.Ch02.S03.S01.I007".toName),
      (bn, "HABook.Ch02.S03.S01.I007".toName),
      (iname, "HigherAlgebra.Operad.PointedOperadTensorUnit".toName)] do
    let some idx := env.getModuleIdxFor? n | throwError "missing module"
    unless env.header.moduleNames[idx.toNat]! == expected do throwError "module mismatch"
  logInfo "RLT_HA_NAMED_TARGET_AND_PROVIDER_OK"

set_option pp.universes true
set_option pp.all true in
#print HASpec.pointedOperadTensorUnit
"""
        # No theorem/proof edits; inspect elaborated named types and axiom dependencies.
        for name in NAMES:
            fixture+=f"\nset_option pp.all true in\n#check @{name}\n#print axioms {name}\n"
        fixture+="\n#print propext\n#print Classical.choice\n#print Quot.sound\n"
        write("Audit.lean",fixture)
        run("native-audit",["lake","env","lean","-DwarningAsError=true",e/"Audit.lean"],r)
        output=(e/"native-audit.log").read_text()
        require("RLT_HA_NAMED_TARGET_AND_PROVIDER_OK" in output,"named correspondence marker absent")
        found={}
        for name in NAMES:
            matches=re.findall(r"'"+re.escape(name)+r"' depends on axioms:\s*\[([^\]]*)\]",output)
            none=re.findall(r"'"+re.escape(name)+r"' does not depend on any axioms",output)
            require(len(matches)+len(none)==1, "missing or duplicate axiom report: "+name)
            found[name]=sorted(x.strip() for x in matches[0].split(",") if x.strip()) if matches else []
        write("axiom-names.json",json.dumps(found,indent=2)+"\n")
        require(all(set(v)<=ALLOWED for v in found.values()),"nonallowed native axiom name")
        dep_check()
        require(not capture("git","status","--porcelain","--untracked-files=no",cwd=r),"tracked HA changes")
        status="NATIVE_TARGET_AND_AUDIT_COMPLETED; independent checking not run"
    except BaseException as ex:
        status="STOPPED: "+str(ex)
        print(status,flush=True)
    finally:
        write("status.txt",status+"\n")
        write("elapsed-seconds.txt",str(time.monotonic()-start)+"\n")
        files=sorted(x for x in e.rglob("*") if x.is_file() and x.name!="SHA256SUMS")
        write("SHA256SUMS","".join(sha(x)+"  "+str(x.relative_to(e))+"\n" for x in files))
        print("EVIDENCE="+str(e),flush=True)
    return 0 if status.startswith("NATIVE_TARGET") else 2

if __name__=="__main__":
    sys.exit(main())
