import os

SENTENCE = "My keys did not lock themselves in; they staged a tiny protest against being carried everywhere and demanded one quiet evening at home."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        print(SENTENCE)

if __name__ == "__main__":
    main()
