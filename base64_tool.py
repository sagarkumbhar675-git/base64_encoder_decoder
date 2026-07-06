import base64
import os
from datetime import datetime

OUTPUT_DIR = "output"


def create_output_dir():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)


def save_to_file(data, prefix):
    create_output_dir()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(
        OUTPUT_DIR,
        f"{prefix}_{timestamp}.txt"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write(data)

    print(f"\n[+] Output saved to: {filename}")


def encode_text():
    text = input("\nEnter text to encode:\n> ")

    encoded = base64.b64encode(
        text.encode("utf-8")
    ).decode("utf-8")

    print("\nEncoded Text:\n")
    print(encoded)

    choice = input("\nSave output? (y/n): ").lower()

    if choice == "y":
        save_to_file(encoded, "encoded")


def decode_text():
    text = input("\nEnter Base64 text:\n> ")

    try:
        decoded = base64.b64decode(
            text
        ).decode("utf-8")

        print("\nDecoded Text:\n")
        print(decoded)

        choice = input("\nSave output? (y/n): ").lower()

        if choice == "y":
            save_to_file(decoded, "decoded")

    except Exception:
        print("\n[-] Invalid Base64 input.")


def banner():
    print("=" * 45)
    print("      Base64 Encoder & Decoder")
    print("=" * 45)


def menu():
    while True:

        banner()

        print("1. Encode Text")
        print("2. Decode Text")
        print("3. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            encode_text()

        elif choice == "2":
            decode_text()

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    menu()