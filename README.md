# pyaes-bruteforce

Tools to assist brute-forcing `pyAesCrypt` `.aes` archives using wordlists.

**WARNING:** These tools are intended for authorized testing only (labs, HTB, CTFs, or systems you own/have written permission to test). Do not use against systems you do not have permission to test.

Make it executable:
chmod +x try_pw.py

python3 pyaes_bruteforce.py -i web_20250806_120723.zip.aes -w /path/to/wordlist.txt -o decrypted.zip
# resume from line N:
python3 pyaes_bruteforce.py -i web_20250806_120723.zip.aes -w /path/to/wordlist.txt -o decrypted.zip -s 100000
