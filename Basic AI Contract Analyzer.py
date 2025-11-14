# Made By Divit Kundan
# Simple rule-based contract analyzer (no NLP)

keywords = {
    "termination": ["terminate", "termination"],
    "payment": ["payment", "fee"],
    "confidentiality": ["confidential", "secrecy"],
    "liability": ["liability", "responsible"],
}

print("Enter contract text below (paste and press ENTER twice):")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines).lower()

print("\n--- Analysis Report ---")

for key, words in keywords.items():
    found = any(word in text for word in words)
    print(f"{key.title()} Clause Found:", "YES" if found else "NO")

print("\nThis is a basic check. Consult a lawyer for real contracts.")
