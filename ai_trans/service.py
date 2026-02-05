from __future__ import annotations

import logging
import time
from typing import Dict

import pyperclip

from .clipboard import read_primary_selection, write_clipboard
from .engine import build_translator
from .notify import send_notification

logger = logging.getLogger(__name__)


def translate_and_output(config: Dict) -> str:
    output_cfg = config.get("output", {})
    notify = bool(output_cfg.get("notify", True))
    clip_out = bool(output_cfg.get("clipboard", True))
    restore_clip = bool(output_cfg.get("restore_clipboard", True))

    original = pyperclip.paste()
    selection = read_primary_selection()
    if not selection.strip():
        if restore_clip:
            pyperclip.copy(original if original is not None else "")
        raise RuntimeError("No text captured from selection")

    translator = build_translator(config)
    src = config.get("translate", {}).get("source_lang", "auto")
    tgt = config.get("translate", {}).get("target_lang", "zh-CN")
    result = translator.translate(selection, src, tgt)

    if notify:
        send_notification("ai-trans", result)

    if clip_out:
        write_clipboard(result)
        if restore_clip:
            time.sleep(0.2)
            pyperclip.copy(original if original is not None else "")
    elif restore_clip:
        pyperclip.copy(original if original is not None else "")

    logger.info("Translated %d chars", len(selection))
    return result


def translate_selection_notify_only(config: Dict) -> str:
    original = pyperclip.paste()
    selection = read_primary_selection()
    if not selection.strip():
        pyperclip.copy(original if original is not None else "")
        raise RuntimeError("No text captured from selection")

    translator = build_translator(config)
    src = config.get("translate", {}).get("source_lang", "auto")
    tgt = config.get("translate", {}).get("target_lang", "zh-CN")
    result = translator.translate(selection, src, tgt)
    send_notification("ai-trans", result)

    pyperclip.copy(original if original is not None else "")
    logger.info("Translated %d chars from selection", len(selection))
    return result
