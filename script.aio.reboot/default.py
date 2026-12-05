# -*- coding: utf-8 -*-
"""Forced reboot helper for CoreELEC / Kodi.

Usage from skin:
    RunScript(script.aio.reboot,reboot)
    RunScript(script.aio.reboot,android)
"""
import subprocess
import sys

import xbmc


def main():
    mode = (sys.argv[1] if len(sys.argv) > 1 else "reboot").lower()
    try:
        xbmc.log("AIO_REBOOT: invoked mode=%s" % mode, xbmc.LOGINFO)
    except Exception:
        pass
    try:
        xbmc.executebuiltin("Dialog.Close(all,true)")
    except Exception:
        pass
    try:
        if mode == "android":
            subprocess.Popen(["/usr/sbin/rebootfromnand"])
            subprocess.Popen(["/bin/sh", "-c", "sleep 2; sync; /sbin/reboot -f"])
        else:
            subprocess.Popen(["/bin/sh", "-c", "sync; /sbin/reboot -f"])
    except Exception as exc:
        try:
            xbmc.log("AIO_REBOOT: error %s" % exc, xbmc.LOGERROR)
        except Exception:
            pass


if __name__ == "__main__":
    main()
