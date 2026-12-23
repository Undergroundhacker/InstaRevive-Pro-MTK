# Repair USB Port Detection (SPD Mode Fix)
import os
import subprocess

def repair_usb_driver():
    print("[+] Repairing USB Driver for MTK...")
    print("[*] Installing MTK VCOM Drivers...")
    os.system("pnputil /add-driver tools/drivers/mtk.inf /install")  # Optional: driver add
    print("[+] Driver install command sent. Manual install may be needed.")

def force_brom_mode():
    print("[+] Force BROM Mode: VolDown + Power (15 sec)")
    input("Jab USB connect ho, Enter dabao...")
    result = subprocess.getoutput("python tools/mtkclient/mtk.py info")
    if "BROM" in result or "Chipset" in result:
        print("[+] BROM Mode Active! Device detected.")
        return True
    else:
        print("[!] Device not detected. Retry.")
        return False
