# MTK BROM Mode Access
from core.usb_repair import force_brom_mode

def enter_mtk_brom():
    if force_brom_mode():
        print("[+] Flashing Preloader Patch...")
        os.system("python tools/mtkclient/mtk.py da --preloader payloads/preloader_patch.bin")
        return True
    return False
