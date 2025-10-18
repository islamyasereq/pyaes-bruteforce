#!/usr/bin/env python3
# pyaes_bruteforce.py
import pyAesCrypt, zipfile, os, sys, argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("-i","--input", default="web_20250806_120723.zip.aes")
parser.add_argument("-w","--wordlist", default="rockyou.txt")
parser.add_argument("-o","--out", default="decrypted.zip")
parser.add_argument("-b","--buffer", type=int, default=64*1024)
parser.add_argument("-s","--start", type=int, default=1)
args = parser.parse_args()

encfile = args.input
outfile = args.out
bufferSize = args.buffer
wordlist = args.wordlist

def is_valid_zip(path):
    try:
        with zipfile.ZipFile(path, 'r') as z:
            return z.testzip() is None
    except Exception:
        return False

with open(wordlist, 'r', errors='ignore') as fh:
    for idx, line in enumerate(fh, 1):
        if idx < args.start:
            continue
        pw = line.rstrip("\n\r")
        try:
            pyAesCrypt.decryptFile(encfile, outfile, pw, bufferSize)
            if is_valid_zip(outfile):
                print("[+] Password found:", pw)
                print("[+] Decrypted zip saved to:", outfile)
                sys.exit(0)
            else:
                os.remove(outfile)
        except Exception:
            # wrong password / decrypt error
            pass
        if idx % 500 == 0:
            print("Tried", idx, "passwords, last:", pw)
print("[-] Password not found in wordlist")
