import requests
import subprocess

class NmapScanTool:
    @staticmethod
    def run(target):
        print(f"\n[+] Running Nmap Scan on {target}...\n")
        try:
            hostname = target.replace("http://", "").replace("https://", "").split('/')[0]
            subprocess.run(["nmap", "-sV", "-Pn", hostname], check=True)
        except FileNotFoundError:
            print("[ERROR] Nmap is not installed.")
        except subprocess.CalledProcessError:
            print("[ERROR] Nmap scan failed.")


class InitialEnumerationTool:
    @staticmethod
    def run(target):
        # Web Application Firewall Detection
        print(f"\n[+] Running WAF Detection on {target}...\n")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
        }
        try:
            response = requests.get(target, headers=headers, timeout=10)
            wafs = {
                'Cloudflare': 'cf-ray',
                'Sucuri': 'X-Sucuri-ID',
                'Amazon': 'X-Amz-Cf-Id',
                'Akamai': 'X-Cache'
            }
            detected = [waf for waf, header in wafs.items() if header in response.headers]
            if detected:
                print(f"[!] WAF Detected: {', '.join(detected)}\n")
            else:
                print("[+] No WAF Detected.\n")
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] {e}\n")

        
        #printing the header of http response
        print(f"\n[+] Running Curl Headers Viewer for {target}...\n")
        try:
            response = requests.get(target, timeout=10)
            print("Response Headers:")
            for header, value in response.headers.items():
                print(f"{header}: {value}")
            print()
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] {e}\n")

        # basic http enumeration
        print(f"\n[+] Running HTTP Enumeration on {target}...\n")
        endpoints = ["/robots.txt", "/admin", "/login", "/dashboard", "/.git", "/config"]
        try:
            for endpoint in endpoints:
                url = target.rstrip("/") + endpoint
                response = requests.get(url, timeout=5)
                print(f"{url} => Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] {e}\n")

class DirbScanTool:
    @staticmethod
    def run(target):
        print(f"\n[+] Running Dirb Scan on {target}...\n")
        try:
            subprocess.run(["dirb", target], check=True)
        except FileNotFoundError:
            print("[ERROR] Dirb is not installed.")
        except subprocess.CalledProcessError:
            print("[ERROR] Dirb scan failed.")

def main():
    tools = {
        "1": ("Initial Enumeration", InitialEnumerationTool),
        "2": ("Dirb Scan", DirbScanTool),
        "3": ("Nmap Scan", NmapScanTool)
    }

    print("=== Web Reconnaissance Tool ===")
    for key, (name, _) in tools.items():
        print(f"{key}. {name}")

    choice = input("Choose a tool (1-3): ").strip()
    if choice not in tools:
        print("Invalid choice.")
        return

    target = input("Enter the target URL (e.g., https://example.com): ").strip()
    if not target.startswith("http"):
        print("Invalid URL format. Please include http:// or https://")
        return

    tools[choice][1].run(target)

if __name__ == "__main__":
    main()
