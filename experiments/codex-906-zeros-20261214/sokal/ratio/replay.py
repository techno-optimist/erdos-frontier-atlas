"""Run the two-root certificates and require the planted failures."""
from pathlib import Path
import subprocess
import sys
import tempfile


def run():
    base = Path(__file__).resolve().parent
    flags = ['-std=c++17','-O3','-fno-fast-math','-ffp-contract=off']
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'check')
        for name in ['count','two','small']:
            print('checking',name,flush=True)
            subprocess.run(['c++',*flags,str(base/(name+'.cpp')),'-o',exe],check=True)
            fail = subprocess.run([exe,'damage'],capture_output=True)
            if fail.returncode != 1 or fail.stderr != b'interval failure\n':
                raise ArithmeticError('missed control in '+name)
            subprocess.run([exe],check=True)
    subprocess.run([sys.executable,'-IB',str(base/'exterior.py')],check=True)


if __name__=='__main__':
    run()
