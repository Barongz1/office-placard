"""Office Artifacts: The One-Line Placard Contest — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The placard: an ordinary stapler catalogued as an ancient artifact — dated c. 2024, forged steel, donated by the intern who stapled his tie to the quarterly report.
TEXT = "Stapler, c. 2024. Forged steel, one born leader. Donated by the intern who stapled his tie to the quarterly report."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
