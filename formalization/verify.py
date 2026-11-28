"""Replay the tournament certificate and check all reported theorem dependencies."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
version = subprocess.check_output(["lean", "--version"], cwd=root, text=True)
if "version 4.30.0," not in version:
    raise SystemExit(f"Expected Lean 4.30.0, got {version.strip()}")

run = subprocess.run(["lean", "Tournament.lean"], cwd=root, text=True,
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
print(run.stdout, end="")
run.check_returncode()
expected = {
    *{f"'TournamentWitness.{name}' depends on axioms: [propext]"
      for name in ("tournament", "triangle_free", "four_colorable", "other_three_colorable")},
    *{f"'TournamentWitness.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
      for name in ("orders", "no_two_any_order", "not_three_colorable")},
}
if set(run.stdout.splitlines()) != expected:
    raise SystemExit("Unexpected theorem names, warnings or axioms")
