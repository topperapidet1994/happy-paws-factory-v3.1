import io
import random
import string
import re
import json
import time
import os
import urllib.parse
import urllib.request
from pathlib import Path

import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


# =========================================================
# การตั้งค่าหลัก
# =========================================================

PAGE_WIDTH = 1240
PAGE_HEIGHT = 1754

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GRAY = (145, 145, 145)
LIGHT_GRAY = (210, 210, 210)

# =========================================================
# ระบบค้นภาพจาก Unsplash / Pexels / Pixabay
# =========================================================
WEB_ASSET_DIR = Path("assets/web_images")
WEB_ASSET_DIR.mkdir(parents=True, exist_ok=True)
WEB_USER_AGENT = "WorksheetGeneratorV2/2.1 (educational worksheet generator)"
UNSPLASH_API_BASE = "https://api.unsplash.com"
DEFAULT_UNSPLASH_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "").strip()
SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}

CATEGORY_TERMS = {
    "Animals": [
        "ant", "bear", "cat", "dog", "elephant", "fish", "frog", "giraffe",
        "lion", "monkey", "mouse", "panda", "penguin", "rabbit", "tiger",
        "turtle", "zebra", "cow", "chicken", "duck",
    ],
    "Fruits": [
        "apple", "banana", "orange", "strawberry", "watermelon", "grape",
        "pear", "pineapple", "peach", "lemon", "lime", "mango", "kiwi",
        "cherry", "blueberry", "raspberry", "coconut", "avocado", "papaya", "melon",
    ],
    "Vehicles": [
        "car", "bus", "truck", "train", "airplane", "helicopter", "boat",
        "bicycle", "motorcycle", "fire truck", "ambulance", "tractor",
        "school bus", "taxi", "police car", "rocket", "submarine", "scooter",
        "van", "dump truck",
    ],
    "Objects": [
        "ball", "book", "pencil", "backpack", "chair", "table", "clock",
        "umbrella", "hat", "shoe", "cup", "spoon", "plate", "scissors",
        "crayon", "ruler", "toy", "kite", "camera", "key",
    ],
}


def _safe_filename(text):
    text = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(text)).strip("_")
    return text[:100] or "image"


def _metadata_path(provider, term):
    return WEB_ASSET_DIR / f"{_safe_filename(provider)}__{_safe_filename(term)}.json"


def _image_path(provider, term):
    return WEB_ASSET_DIR / f"{_safe_filename(provider)}__{_safe_filename(term)}.png"


def _http_json(url, headers=None):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": WEB_USER_AGENT, **(headers or {})},
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))


def _download_bytes(url, headers=None):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": WEB_USER_AGENT, **(headers or {})},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()

