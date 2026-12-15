# make_sample.py: writes a participant list of any length, to try a large run.
import csv
import sys

FIRST = ["Amara", "Benjamin", "Chloé", "Daniel", "Emily", "Farid", "Grace", "Hiroshi", "Isabella", "Jakub", "Kavya", "Łukasz",
         "Mateo", "Nadia", "Oluwaseun", "Priya", "Quentin", "Rosa", "Søren", "Tamara", "Umar", "Valentina", "William", "Ximena", "Yusuf"]
LAST = ["Okonkwo", "Carter", "Lefèvre", "O'Brien", "Zhang", "Haddad", "Lindqvist", "Tanaka", "Fernández", "Wójcik",
        "Raghunathan", "Żak", "Silva", "Petrova", "Adeyemi", "Sharma", "Moreau", "Martínez", "Jensen", "Novak"]


def main() -> None:
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["name", "certificate_id", "completed_on", "distinction"])
    for n in range(count):
        name = f"{FIRST[n % len(FIRST)]} {LAST[(n // len(FIRST) + n % len(FIRST)) % len(LAST)]}"
        out.writerow([name, f"CSE-2026-{n + 1:04d}", "2026-12-11", "yes" if n % 9 == 0 else ""])


if __name__ == "__main__":
    main()
