# -*- coding: utf-8 -*-
"""Forced reboot helper for CoreELEC / Kodi.

Usage from skin:
    RunScript(script.aio.reboot,reboot)
    RunScript(script.aio.reboot,android)
"""
import subprocess
import sys

import xbmc
import xbmcgui


def _run(cmd, timeout=10):
    try:
        subprocess.run(cmd, timeout=timeout)
    except Exception:
        pass


def main():
    mode = (sys.argv[1] if len(sys.argv) > 1 else "reboot").lower()
    try:
        xbmc.executebuiltin("Dialog.Close(all,true)")
    except Exception:
        pass
    try:
        if mode == "android":
            _run(["/usr/sbin/rebootfromnand"])
            _run(["/bin/sync"])
            _run(["/sbin/reboot", "-f"])
        else:
            _run(["/bin/sync"])
            _run(["/sbin/reboot", "-f"])
    except Exception as exc:
        try:
            xbmcgui.Dialog().notification("AIO Reboot", str(exc)[:120], time=4000)
        except Exception:
            pass


if __name__ == "__main__":
    main()
