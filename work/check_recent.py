import os
import glob

recent_dir = os.path.expandvars(r'%APPDATA%\Microsoft\Windows\Recent')
print("Recent files in Windows:")
if os.path.exists(recent_dir):
    files = glob.glob(os.path.join(recent_dir, '*'))
    files.sort(key=os.path.getmtime, reverse=True)
    for f in files[:25]:
        print(os.path.basename(f), os.path.getmtime(f))

