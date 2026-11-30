import os


excuse = "I missed the deadline because a wedding photographer mistook me for the groom, and the bride backed him up."
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(excuse + "\n")
