import os
missing=[l.strip() for l in open("required_files.txt") if l.strip() and not os.path.exists(l.strip())]
print("All assets found!" if not missing else "Missing files:\n"+"\n".join(missing))
