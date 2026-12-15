"""Check both profile integrals and the order-comparison certificates."""
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def main():
    flags = ['-std=c++17', '-O3', '-fno-fast-math', '-ffp-contract=off']
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'norm')
        src = HERE/'norm.cpp'
        text = src.read_text()
        if text.count('total.h<.07') != 1:
            raise ArithmeticError("missing norm control")
        other = Path(tmp)/'tight.cpp'
        other.write_text(text.replace('total.h<.07','total.h<.06'))
        for path in (src,other):
            subprocess.run(['c++', *flags, str(path), '-o', exe], check=True)
            if path == src:
                subprocess.run([exe], check=True)
            else:
                result = subprocess.run([exe], capture_output=True)
                if result.returncode!=1 or result.stderr!=b'interval failure\n':
                    raise ArithmeticError("missed integral control")
                print('Tighter integral cutoff rejected', flush=True)
    for name in ('profile','convex','separate'):
        print('Checking',name,flush=True)
        subprocess.run([sys.executable,'-IB',str(HERE/(name+'.py'))],check=True)


if __name__ == '__main__':
    main()
