"""Small controls for the three host choices and sparse input conversion."""
from pathlib import Path
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
tail = runpy.run_path(str(HERE / "after.py"))
base, bank = tail["base"], tail["bank"]


def execute(cmd, data, accept):
    p = subprocess.run(cmd, input=data, capture_output=True)
    if (p.returncode == 0) != accept:
        raise RuntimeError(f"wrong outcome for {cmd}, {p.stderr!r}")
    if not accept and b"REJECT" not in p.stderr:
        raise RuntimeError("expected a checked rejection")
    return p


def main():
    base.confirm_bank(bank)
    with tempfile.TemporaryDirectory() as path:
        tmp = Path(path)
        gen, read, translate = [base.compile_program(tmp, name)
                                for name in ("after", "after_check", "ranks")]
        challenges = [(1, 1), (1, 13), (42087, 67)]
        payload = tail["encode"](challenges)
        other = subprocess.check_output([translate, "--reverse"], input=payload)
        if subprocess.check_output([translate, "--translate"], input=other) != payload:
            raise RuntimeError("number conversion")
        intro = b"3\n" + payload
        rank_intro = b"3\n" + other
        for current, wrong, word in [
                ("ordinary", "changed", b"0"*19 + b"\n"),
                ("changed", "ordinary", b"0"*17 + b"20\n"),
                ("third", "changed", b"0"*17 + b"30\n")]:
            make = [gen, bank, "2", current]
            verify = [read, bank, current]
            positive = execute(make, intro+word, True)
            if not positive.stdout.startswith(b"N19v1\nHA"):
                raise RuntimeError("expected a strict removal")
            proof = positive.stdout
            second = execute(verify, rank_intro+proof, True)
            for p in (positive, second):
                if b"missing 1\nGAPS\n" not in p.stderr:
                    raise RuntimeError("unexpected coverage")
            base.compare_reports([p.stderr.split(b"GAPS\n")[1] for p in (positive, second)],
                                 translate, base.TOTAL-1)
            execute([gen, bank, "1", wrong], intro+word, False)
            execute(make, b"2\n0 1\n0 1\n"+word, False)
            execute(verify, b"2\n0 1\n0 1\n"+proof, False)
            execute(verify, rank_intro+proof[:-1], False)
            execute(verify, rank_intro+proof+b"!", False)
            execute(verify, rank_intro+proof[:8]+b"\xff"+proof[9:], False)
        print("PASS three positive host tests and eighteen damaged input controls")


if __name__ == "__main__":
    main()
