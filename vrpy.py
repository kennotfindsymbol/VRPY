import socket
import sys
import time

def vrfy_smtp(target, port, wordlist_path):
    try:
        with open(wordlist_path, 'r') as file:
            usernames = file.read().splitlines()
    except IOError:
        print("Error: Unable to open wordlist file.")
        sys.exit(1)
    
    # Statistics tracking
    total_tested = 0
    successful = []
    failed = 0
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    def connect():
        try:
            s.connect((target, port))
            banner = s.recv(1024).decode().strip()
            print("[*] Server banner:", banner)
        except socket.error as e:
            print(f"Connection error: {e}")
            sys.exit(1)

    connect()

    for user in usernames:
        checked = False
        while not checked:
            cmd = f"VRFY {user}\r\n"
            try:
                s.send(cmd.encode())
                response = s.recv(1024).decode().strip()
                print(f"VRFY {user} --> {response}")

                if "421" in response or "too many errors" in response.lower():
                    print("[!] Too many errors, sleeping for 10 seconds")
                    time.sleep(10)
                    print("[*] Reconnecting...")
                    s.close()
                    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    connect()
                    # Will retry this user in the next loop iteration
                else:
                    # User was checked, record result
                    total_tested += 1
                    if response.startswith("2"):  # 2xx = success
                        successful.append(user)
                    else:
                        failed += 1
                    checked = True
                    time.sleep(1)  # delay between requests to avoid throttling
            except socket.error as e:
                print(f"Communication error: {e}")
                break

    s.close()
    
    # Print summary
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print(f"Total tested: {total_tested}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {failed}")
    if successful:
        print("\nValid usernames:")
        for username in successful:
            print(f"  - {username}")
    print("="*50)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python vrfy_scan.py <target_ip> <port> <wordlist_file>")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    port = int(sys.argv[2])
    wordlist_file = sys.argv[3]

    vrfy_smtp(target_ip, port, wordlist_file)
