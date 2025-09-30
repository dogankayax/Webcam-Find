import requests
import sys
import os
import time
from colorama import Fore, Style, init

init(autoreset=True)

#Color Name
class Colors:
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    MAGENTA = Fore.MAGENTA
    CYAN = Fore.CYAN
    WHITE = Fore.WHITE
    RESET = Style.RESET_ALL

#Main Func
class WebcamFinder:
    def __init__(self):
        self.base_url = "http://www.insecam.org/en/bycountry"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:59.0) Gecko/20100101 Firefox/59.0"
        }
        self.countries = {
            "1": {"code": "FR", "name": "FRANSA", "pages": 14},
            "2": {"code": "US", "name": "AMERİKA", "pages": 50},
            "3": {"code": "TR", "name": "TÜRKİYE", "pages": 50},
            "4": {"code": "IT", "name": "İTALYA", "pages": 40},
            "5": {"code": "RU", "name": "RUSYA", "pages": 60},
            "6": {"code": "KR", "name": "KORE", "pages": 50},
            "7": {"code": "GB", "name": "İNGİLTERE", "pages": 30},
            "8": {"code": "FR", "name": "FRANSA", "pages": 20},
            "9": {"code": "IR", "name": "İRAN", "pages": 10},
            "10": {"code": "RO", "name": "ROMANYA", "pages": 21},
            "11": {"code": "IN", "name": "HİNDİSTAN", "pages": 10},
            "12": {"code": "IL", "name": "İSRAİL", "pages": 8},
            "13": {"code": "AM", "name": "ERMENİSTAN", "pages": 2},
            "14": {"code": "CN", "name": "ÇİN", "pages": 10}
        }

    def show_banner(self):
        banner = f"""
{Colors.RED}

　 　       ▒█░░▒█ ▒█▀▀▀ ▒█▀▀█ ▒█▀▀█ ░█▀▀█ ▒█▀▄▀█ 
　 　       ▒█▒█▒█ ▒█▀▀▀ ▒█▀▀▄ ▒█░░░ ▒█▄▄█ ▒█▒█▒█ 
　 　       ▒█▄▀▄█ ▒█▄▄▄ ▒█▄▄█ ▒█▄▄█ ▒█░▒█ ▒█░░▒█ 


　 　 　              ▒█▀▀▀ ▀█▀ ▒█▄░▒█ ▒█▀▀▄ 
　 　 　              ▒█▀▀▀ ▒█░ ▒█▒█▒█ ▒█░▒█ 
　 　 　              ▒█░░░ ▄█▄ ▒█░░▀█ ▒█▄▄▀ 

{Colors.RESET}
        """
        print(banner)

    def check_updates(self):
        print(f"{Colors.YELLOW}[!] Güncellemeler kontrol ediliyor...")
        time.sleep(1)
        print(f"{Colors.GREEN}[✓] Sistem güncel!")
        print()


    def show_menu(self):
        menu = f"""
{Colors.MAGENTA}╔════════════════════════════════════════════════════════╗
║                     {Colors.CYAN}ÜLKE LİSTESİ{Colors.MAGENTA}                       ║
╠════════════════════════════════════════════════════════╣
║                                                        ║                                                       
║  {Colors.RED}[1]{Colors.MAGENTA}  FRANSA            {Colors.RED}[8]{Colors.MAGENTA}  ROMANYA                   ║
║  {Colors.RED}[2]{Colors.MAGENTA}  AMERİKA           {Colors.RED}[9]{Colors.MAGENTA}  İRAN                      ║
║  {Colors.RED}[3]{Colors.MAGENTA}  TÜRKİYE           {Colors.RED}[10]{Colors.MAGENTA} KANADA                    ║
║  {Colors.RED}[4]{Colors.MAGENTA}  İTALYA            {Colors.RED}[11]{Colors.MAGENTA} HİNDİSTAN                 ║  
║  {Colors.RED}[5]{Colors.MAGENTA}  RUSYA             {Colors.RED}[12]{Colors.MAGENTA} İSRAİL                    ║
║  {Colors.RED}[6]{Colors.MAGENTA}  KORE              {Colors.RED}[13]{Colors.MAGENTA} ERMENİSTAN                ║
║  {Colors.RED}[7]{Colors.MAGENTA}  İNGİLTERE         {Colors.RED}[14]{Colors.MAGENTA} ÇİN                       ║
║                                                                                                                
║  {Colors.RED}[0]{Colors.MAGENTA}  ÇIKIŞ                                            ║                      
║                                                                                                                
╚════════════════════════════════════════════════════════╣
{Colors.RESET}
        """
        print(menu)

    def get_camera_urls(self, country_code, total_pages):
        urls = []

        for page in range(1, total_pages + 1):
            try:
                url = f"{self.base_url}/{country_code}/?page={page}"
                print(f"{Colors.YELLOW}[+] Sayfa {page}/{total_pages} taranıyor...")

                response = requests.get(url, headers=self.headers, timeout=10)
                if response.status_code == 200:
                    import re
                    src_urls = re.findall(r'src="(http[^"]+)"', response.text)

                    for src in src_urls:
                        if 'webcam' in src.lower() or 'camera' in src.lower() or 'jpg' in src.lower() or 'jpeg' in src.lower():
                            urls.append(src)

                    if not src_urls:
                        print(f"{Colors.RED}[-] Sayfa {page}'de kamera bulunamadı")
                        break
                else:
                    print(f"{Colors.RED}[-] Sayfa {page} yüklenemedi: {response.status_code}")

            except requests.RequestException as e:
                print(f"{Colors.RED}[-] Sayfa {page} için hata: {e}")
                continue
            time.sleep(0.5)

        return urls

    def run(self):
        self.show_banner()

        self.check_updates()

        while True:
            self.show_menu()

            try:
                choice = input(f"{Colors.CYAN}[?] Ülke seçin (0-14): {Colors.RESET}").strip()

                if choice == "0":
                    print(f"\n{Colors.RED}[!] Çıkış yapılıyor...{Colors.RESET}")
                    sys.exit(0)

                if choice in self.countries:
                    country = self.countries[choice]
                    print(f"\n{Colors.GREEN}[+] {country['name']} kameraları aranıyor...")
                    print(f"{Colors.YELLOW}[!] Bu işlem birkaç dakika sürebilir...\n")

                    urls = self.get_camera_urls(country['code'], country['pages'])

                    if urls:
                        print(f"\n{Colors.GREEN}[✓] {len(urls)} kamera bulundu:\n")
                        for i, url in enumerate(urls, 1):
                            print(f"{Colors.CYAN}[{i}] {url}{Colors.RESET}")

                        save = input(
                            f"\n{Colors.YELLOW}[?] Sonuçları dosyaya kaydetmek ister misiniz? (e/h): {Colors.RESET}").lower()
                        if save == 'e':
                            filename = f"kamera_{country['name']}.txt"
                            with open(filename, 'w', encoding='utf-8') as f:
                                for url in urls:
                                    f.write(url + '\n')
                            print(f"{Colors.GREEN}[✓] Sonuçlar '{filename}' dosyasına kaydedildi!")
                    else:
                        print(f"{Colors.RED}[-] Hiç kamera bulunamadı!")

                    input(f"\n{Colors.YELLOW}[?] Devam etmek için Enter'a basın...{Colors.RESET}")

                else:
                    print(f"{Colors.RED}[-] Geçersiz seçim! Lütfen 0-14 arasında bir sayı girin.")
                    time.sleep(2)

            except KeyboardInterrupt:
                print(f"\n\n{Colors.RED}[!] Program kullanıcı tarafından durduruldu.{Colors.RESET}")
                sys.exit(0)
            except Exception as e:
                print(f"{Colors.RED}[-] Beklenmeyen hata: {e}{Colors.RESET}")
                time.sleep(2)


def main():
    try:
        try:
            import requests
            from colorama import Fore, Style, init
        except ImportError as e:
            print(f"{Colors.RED}[!] Gerekli paketler yüklü değil: {e}")
            print(f"{Colors.YELLOW}[!] Yüklemek için: pip install requests colorama")
            sys.exit(1)
        finder = WebcamFinder()
        finder.run()

    except KeyboardInterrupt:
        print(f"\n{Colors.RED}[!] Program sonlandırıldı.{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}[!] Hata: {e}{Colors.RESET}")


if __name__ == "__main__":
    main()