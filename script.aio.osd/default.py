# -*- coding: utf-8 -*-
import json
import sys

import xbmc

WINDOWS = {"audio": (6206, "audiostreams", "currentaudiostream"),
           "subtitle": (6207, "subtitles", "currentsubtitle")}


def rpc(method, params):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    try:
        result = xbmc.executeJSONRPC(json.dumps(payload))
        return json.loads(result).get("result") or {}
    except Exception:
        return {}


def prepare(mode):
    listid, streams_key, current_key = WINDOWS[mode]
    result = rpc("Player.GetProperties", {"playerid": 1, "properties": [streams_key, current_key]})
    streams = result.get(streams_key) or []
    current = (result.get(current_key) or {}).get("index")
    count = len(streams)
    target = current if count > 5 and current is not None and current < count else 0
    xbmc.executebuiltin("SetProperty(AIO.StreamFocus,%d,Home)" % target)
    # One second after the panel is opened (skin opens it synchronously) jump to the
    # target position in the main thread, so the list never scrolls visibly.
    alarm = "AlarmClock(aiofocus_%s,SetFocus(%d,%d,absolute),00:01,silent)" % (mode, listid, target)
    xbmc.executebuiltin(alarm)
    xbmc.log("AIO_OSD: prepare %s count=%d target=%d" % (mode, count, target), xbmc.LOGINFO)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode in WINDOWS:
        prepare(mode)