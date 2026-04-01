import json
import argparse
from utils import process_image


def main():

    data = process_image("input/1_zh.jpg", draw=False)

    # with open("ocr_results.json", "w", encoding="utf-8") as f:
    #     json.dump(data, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
