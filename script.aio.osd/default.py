# -*- coding: utf-8 -*-
import json
import sys

import xbmc
import xbmcgui

WINDOW_AUDIO = 1146
WINDOW_SUBTITLE = 1147


def rpc(method, params):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    try:
        result = xbmc.executeJSONRPC(json.dumps(payload))
        return json.loads(result).get("result") or {}
    except Exception:
        return {}


def get_stream_state(mode):
    props = ["audiostreams", "currentaudiostream", "subtitles", "currentsubtitle"]
    result = rpc("Player.GetProperties", {"playerid": 1, "properties": props})
    if mode == "audio":
        streams = result.get("audiostreams") or []
        current = (result.get("currentaudiostream") or {}).get("index")
    else:
        streams = result.get("subtitles") or []
        current = (result.get("currentsubtitle") or {}).get("index")
    return len(streams), current


def main(mode):
    count, current = get_stream_state(mode)
    # Five or fewer options all fit in the panel; no positioning needed.
    if count > 5 and current is not None and current < count:
        xbmc.executebuiltin("SetProperty(AIO.StreamFocus,%d,Home)" % current)
    else:
        xbmc.executebuiltin("ClearProperty(AIO.StreamFocus,Home)")
    window = WINDOW_AUDIO if mode == "audio" else WINDOW_SUBTITLE
    xbmc.executebuiltin("ActivateWindow(%d)" % window)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode in ("audio", "subtitle"):
        kodi_log = "AIO_OSD: mode=%s" % mode
        xbmc.log(kodi_log, xbmc.LOGINFO)
        main(mode)