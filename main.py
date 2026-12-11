import os

JOKE = "My vacuum schedules its own cleaning, judges my crumbs, and filed a formal complaint about the dog — I don't live here anymore, I just pay rent to the appliances."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote {len(JOKE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
