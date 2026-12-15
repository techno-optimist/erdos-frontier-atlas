"""All local checks for the coprime divisor notes. Standard library only."""
from pathlib import Path
from runpy import run_path


def main():
    for program in ("verify", "upper", "power_check", "powers", "tighter", "combined",
                    "chain", "overlap", "chains", "mark", "nearest", "tall",
                    "tall_check", "longlimit", "strings", "regime", "mates", "integer"):
        print("\nRunning", program+".py", flush=True)
        run_path(str(Path(__file__).with_name(program+".py")),run_name="__main__")
    print("PASS all divisor checks")


if __name__=="__main__":
    main()
