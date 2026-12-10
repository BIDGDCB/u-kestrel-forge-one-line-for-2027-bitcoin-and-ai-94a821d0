import os

ENTRY = 'My guess: by Dec 31, 2027, at least 5% of Bitcoin transactions will be AI agents paying each other for compute or data, with no human clicking approve.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
