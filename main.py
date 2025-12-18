import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.ui import create_interface
from src.config import API_KEY


def main():
    if not API_KEY:
        print("⚠️ CẢNH BÁO: Không tìm thấy API_KEY!")
        sys.exit(1)

    interface = create_interface(api_key=API_KEY)
    interface.launch(share=True, debug=True)


if __name__ == "__main__":
    main()
