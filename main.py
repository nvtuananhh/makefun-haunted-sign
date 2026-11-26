import os

ENTRY = "The ghost in Rack 7 has been on hold with IT since 1811. Please do not hang up on him."

def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
