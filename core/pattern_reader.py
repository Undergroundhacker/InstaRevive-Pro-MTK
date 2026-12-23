# Read & Decode Gesture Pattern
import os
import hashlib

def read_pattern():
    print("[+] Reading gesture.key...")
    os.system("adb pull /data/system/gesture.key")
    if not os.path.exists("gesture.key"):
        print("[!] gesture.key not found. Maybe already erased.")
        return
    
    with open("gesture.key", "rb") as f:
        data = f.read()
        sha1 = hashlib.sha1(data).hexdigest()
    
    print(f"[+] Raw SHA1: {sha1}")
    print("[💡] Use online decoder: https://github.com/PentesterES/AndroidPatternLock")
    print("[⚠️] Brute-force needed to decode pattern from SHA1")
