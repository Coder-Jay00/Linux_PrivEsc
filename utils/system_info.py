import platform
import os
import pwd

def collect():
    info = {}
    try:
        info['os'] = platform.system() + " " + platform.release()
        info['kernel'] = platform.release()
        info['user'] = pwd.getpwuid(os.getuid()).pw_name
        info['uid'] = os.getuid()
    except Exception as e:
        info['error'] = str(e)
    return info
