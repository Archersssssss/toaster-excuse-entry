import os
os.makedirs("/output", exist_ok=True)
line = "I didn't burn your toast, I gave it a tan so it could finally feel confident next to your coffee."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
