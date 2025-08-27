import re
import os

def clean_commas(path, output_path=None, encoding="utf-8"):
    """
    Removes all commas in the CSV except those immediately preceded by a digit (0-9).
    """
    tmp_path = output_path or (path + ".tmp")

    pattern = re.compile(r"(?<![0-9]),")

    with open(path, "r", encoding=encoding, newline="") as src, \
         open(tmp_path, "w", encoding=encoding, newline="\n") as dst:
        for line in src:
            cleaned = pattern.sub("", line.rstrip("\r\n"))
            dst.write(cleaned + "\n")

    if output_path is None:
        os.replace(tmp_path, path)

# Example usage:
clean_commas("naics-e.csv")
