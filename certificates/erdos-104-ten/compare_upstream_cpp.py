"""Optional comparison against both disputed counts using the published C++ checker."""
from pathlib import Path
import hashlib
import json
import subprocess
import time


def main():
    source = Path("scratch/fransys/rhombus.cpp")
    exe = source.with_suffix("")
    blob = source.read_bytes()
    digest = hashlib.sha1(b"blob "+str(len(blob)).encode()+b"\0"+blob).hexdigest()
    if digest != "9619506be980241051283d6694048d1c799da6a6":
        raise SystemExit("Unrecognized source")
    print("fransys-code/unit-circles-nine-points rhombus.cpp blob",digest)
    subprocess.run(["clang++","-std=c++17","-O2",str(source),"-o",str(exe)],check=True)
    for n, expected in ((10,1266),(9,78445)):
        start = time.monotonic()
        if n==10:
            stream = Path("n10m26.jsonl").open("rb")
        else:
            generation = subprocess.Popen(["./census","9","19","8"],stdout=subprocess.PIPE,
                                          stderr=subprocess.DEVNULL)
            stream = generation.stdout
        buf = bytearray()
        count = 0
        with stream:
            for line in stream:
                s = json.loads(line)
                if not all(0<=a<b<c<n for a,b,c in s):
                    raise ValueError("invalid input")
                buf.extend(f"{n} {len(s)} ".encode())
                buf.extend(" ".join(str(i) for tri in s for i in tri).encode())
                buf.append(10)
                count+=1
        if n==9 and generation.wait():
            raise ValueError("local generation failed")
        if count!=expected:
            raise ValueError("input size mismatch")
        print(n,"points",count,"cases at",round(time.monotonic()-start,2),"s")
        trial=subprocess.run([str(exe)],input=buf,capture_output=True,check=True)
        rows=trial.stdout.splitlines()
        print(n,"points",len(rows),"checked",rows.count(b"1"),"pass at",
              round(time.monotonic()-start,2),"s")
        if len(rows)!=expected or rows.count(b"1")!=expected:
            raise ValueError("published C++ comparison failed")


if __name__=="__main__":
    main()
