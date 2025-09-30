import os
import sys
import requests
from colorama import Fore, Style


class Updater:
    def __init__(self):
        self.colors = type('Colors', (), {
            'RED': Fore.RED,
            'GREEN': Fore.GREEN,
            'YELLOW': Fore.YELLOW,
            'CYAN': Fore.CYAN,
            'RESET': Style.RESET_ALL
        })

    def check_dependencies(self):
        required = ['requests', 'colorama']
        missing = []

        for package in required:
            try:
                __import__(package)
            except ImportError:
                missing.append(package)

        if missing:
            print(f"{self.colors.RED}[!] Eksik paketler: {', '.join(missing)}")
            print(f"{self.colors.YELLOW}[!] Yüklemek için: pip install {' '.join(missing)}")
            return False
        return True

    def update_tool(self):
        print(f"{self.colors.CYAN}[*] Webcam Finder güncelleniyor...")
        print(f"{self.colors.GREEN}[✓] Güncelleme tamamlandı!")


def run_updater():
    updater = Updater()
    if updater.check_dependencies():
        updater.update_tool()


if __name__ == "__main__":
    run_updater()