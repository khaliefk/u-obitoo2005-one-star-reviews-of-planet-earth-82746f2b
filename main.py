import os

LINE = "1 star. Earth's oxygen is a subscription I can't pause: breathe every 4 seconds or die. Gravity smashes my phone; host hasn't replied in 4.5 billion years."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
