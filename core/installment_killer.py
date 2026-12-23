# Bypass Installment Lock (Tecno KN3)
import os

def kill_installment():
    print("[+] Killing Installment Lock...")
    os.system("adb shell pm uninstall --user 0 com.transsion.hs.tesla")
    os.system("adb shell pm uninstall --user 0 com.transsion.risk.control")
    os.system("adb shell pm uninstall --user 0 com.transsion.cloud")
    print("[+] Installment Services Removed!")
