import os
import time
import platform

def sandbox_check():
    try:
        # Basic checks for sandbox
        if platform.system() == "Windows":
            import psutil
            if psutil.cpu_count() < 2:
                return False
            if os.environ.get("USERNAME") in ["sandbox", "maltest"]:
                return False
        time.sleep(2)  # Delay for sandbox evasion
        return True
    except:
        return False
