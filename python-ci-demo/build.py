import shutil
import os

os.makedirs("dist", exist_ok=True)

shutil.copy("app.py", "dist/app.py")

print("Build completed.")