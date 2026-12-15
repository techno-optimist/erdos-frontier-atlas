"""Run the joint power and crossing certificates and require the planted failures."""
from pathlib import Path
import subprocess
import sys
import tempfile


def run():
    base = Path(__file__).resolve().parent
    flags = ['-std=c++17','-O3','-fno-fast-math','-ffp-contract=off']
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'check')
        for name in ['cone','three']:
            print('checking',name,flush=True)
            subprocess.run(['c++',*flags,str(base/(name+'.cpp')),'-o',exe],check=True)
            fail = subprocess.run([exe,'damage'],capture_output=True)
            if fail.returncode != 1 or fail.stderr != b'interval failure\n':
                raise ArithmeticError('missed control in '+name)
            subprocess.run([exe],check=True)
    for name in ['controls', 'direct', 'alternate', 'cone', 'three']:
        print('checking',name,flush=True)
        subprocess.run([sys.executable,'-IB',str(base/(name+'.py'))],check=True)


if __name__=='__main__':
    run()
