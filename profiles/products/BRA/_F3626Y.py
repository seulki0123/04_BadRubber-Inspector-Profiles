from dataclasses import replace

from profiles._schema import Profile
from profiles.products.BRA.base import build_profile as _build_base


_CLASSIFY_CLASSES = {
    0:  {"description": "NG-수분",                  "name": "wet",                  "color": (0, 0, 255),     "pass": False},
    1:  {"description": "NG-수분-테두리쪽",          "name": "wet",                  "color": (0, 0, 255),     "pass": False},
    2:  {"description": "NG-지렁이",                 "name": "other-rubber",         "color": (0, 0, 255),     "pass": False},
    3:  {"description": "NG-지렁이-테두리쪽",        "name": "other-rubber",         "color": (0, 0, 255),     "pass": False},
    4:  {"description": "OK-갈라짐",                 "name": "drain",                "color": (255, 255, 255), "pass": False},
    5:  {"description": "OK-갈라짐-테두리쪽",        "name": "drain-edge",           "color": (255, 255, 255), "pass": False},
    6:  {"description": "OK-검정배경-날개삐쭉",       "name": "black-wings",          "color": (255, 255, 255), "pass": False},
    7:  {"description": "OK-그냥고무",               "name": "rubber",               "color": (255, 255, 255), "pass": False},
    8:  {"description": "OK-양각-밝은",              "name": "dash-light",           "color": (255, 255, 255), "pass": False},
    9:  {"description": "OK-양각-어두운",            "name": "dash-dark",            "color": (255, 255, 255), "pass": False},
    10: {"description": "OK-조명배경-날개삐쭉",      "name": "light-wings",          "color": (255, 255, 255), "pass": False},
    11: {"description": "OK-조명배경-모서리",         "name": "light-edge",           "color": (255, 255, 255), "pass": False},
    12: {"description": "OK-테두리-아래-거의배경",    "name": "edge-bottom-light",    "color": (255, 255, 255), "pass": False},
    13: {"description": "OK-테두리-아래-날개많이",    "name": "edge-bottom-wings",    "color": (255, 255, 255), "pass": False},
    14: {"description": "OK-테두리-아래-날개중간",    "name": "edge-bottom-wings-middle", "color": (255, 255, 255), "pass": False},
    15: {"description": "OK-테두리-옆",              "name": "edge-side",            "color": (255, 255, 255), "pass": False},
    16: {"description": "OK-테두리-튀어나온",        "name": "edge-up",              "color": (255, 255, 255), "pass": False},
}

_SEGMENT_CLASSES = {
    0: {"description": "other-rubber", "name": "other-rubber", "color": None, "pass": False},
    1: {"description": "wet",          "name": "wet",          "color": None, "pass": False},
}

_BIG_SEGMENT_CLASSES = {
    0: {"description": "wet",          "name": "wet",          "color": None, "pass": False},
    1: {"description": "other-rubber", "name": "other-rubber", "color": None, "pass": False},
}

def build_profile(checkpoint_root: str) -> Profile:
    root = checkpoint_root.rstrip("/")
    base = _build_base(checkpoint_root)
    return replace(
        base,
        classify_classes=_CLASSIFY_CLASSES,
        segment_classes=_SEGMENT_CLASSES,
        classifier={
            "checkpoint": f"{root}/defect/classify/weights/SSBR/G2-F3626Y+2550H/03_01+02/260403_(03_01+02)_erasing0.0_E30/weights/best.pt",
            "imgsz": 640,
            "threshold": 0.0,
        },
        segmenter=[
            {
                "checkpoint": f"{root}/defect/segment/weights/SSBR/G2-F3626Y+2550H/12_10-2+11/weights/best.pt",
                "imgsz": 640,
                "threshold": 0.9,
                "target": "crop",
                "classes": _SEGMENT_CLASSES,
            },
            {
                "checkpoint": f"{root}/defect/segment_big/weights/BR-A/F3626Y/02_F3626Y_big/weights/best_server_py310.pt",
                "imgsz": 640,
                "threshold": 0.25,
                "target": "full",
                "classes": _BIG_SEGMENT_CLASSES,
            },
        ],
    )
