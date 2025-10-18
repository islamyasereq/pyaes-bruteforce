# pyaes-bruteforce

Tools to assist brute-forcing `pyAesCrypt` `.aes` archives using wordlists.

**WARNING:** These tools are intended for authorized testing only (labs, HTB, CTFs, or systems you own/have written permission to test). Do not use against systems you do not have permission to test.

Make it executable:
chmod +x try_pw.py

python3 pyaes_bruteforce.py -i web_20250806_120723.zip.aes -w /path/to/wordlist.txt -o decrypted.zip
# resume from line N:
python3 pyaes_bruteforce.py -i web_20250806_120723.zip.aes -w /path/to/wordlist.txt -o decrypted.zip -s 100000

### Quick operational notes
- Replace `web_20250806_120723.zip.aes` with your encrypted filename in the scripts or pass via args (serial script supports `-i`).
- Always run with `python3` to ensure the same interpreter that has `pyAesCrypt` installed: `python3 pyaes_bruteforce.py ...`
- Monitor disk space — invalid decrypted files are removed, but running many workers creates temporary `candidate_<pid>.zip` files briefly.
- Use small targeted lists first, then scale up with `parallel` if needed.
