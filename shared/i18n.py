"""Lightweight UI localization for WanGP (WANGP-CN fork).

Patches gradio component constructors so that the label / info /
placeholder / title kwargs and the first positional argument of text
bearing components (Tab, TabItem, Accordion, AccordionItem, Markdown,
Button) are translated from English into the configured UI language.

Translation is a plain dictionary lookup against
``shared/i18n_<lang>.json``.  Any string without a dictionary entry
passes through unchanged, so missing translations degrade gracefully
back to English instead of breaking the UI.

Toast helpers (``gr.Info`` / ``gr.Warning`` / ``gr.Success`` /
``gr.Error``) are wrapped as well: exact dictionary hits are replaced
and, failing that, a small set of known f-string prefixes (used by
runtime messages such as ``Configuration was not saved: <details>``)
is matched so the static part of dynamic messages is translated too.

Usage (see wgp.py):
    from shared import i18n
    i18n.activate(server_config.get("UI_language", "en"))

The language is read once at startup; changing it requires a restart,
which is why the setting is labelled "(requires restart)".
"""

from __future__ import annotations

import functools
import importlib
import inspect
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))

# kwargs translated on every patched component constructor
KWARG_KEYS = ("label", "info", "placeholder", "title")

# components whose FIRST POSITIONAL argument is user visible text
POSITIONAL_TEXT_COMPONENTS = {
    "Tab",
    "TabItem",
    "Accordion",
    "AccordionItem",
    "Markdown",
    "Button",
    # gr.UploadButton / gr.DownloadButton both take ``label`` as first arg
    "UploadButton",
    "DownloadButton",
}

# every component class whose __init__ we wrap (kwargs translation)
COMPONENT_NAMES = (
    "Button",
    "Textbox",
    "Text",
    "Dropdown",
    "Slider",
    "Checkbox",
    "CheckboxGroup",
    "Radio",
    "Number",
    "Markdown",
    "HTML",
    "Tab",
    "TabItem",
    "Accordion",
    "AccordionItem",
    "Image",
    "ImageEditor",
    "Video",
    "Audio",
    "File",
    "Files",
    "Gallery",
    "UploadButton",
    "DownloadButton",
    "JSON",
)

# components whose visible option labels live in choices=(label, value) tuples
CHOICE_COMPONENTS = ("Radio", "Dropdown", "CheckboxGroup")

# buttons show their caption in value= when it is not given as label
STRING_VALUE_COMPONENTS = ("Button", "UploadButton", "DownloadButton")

# third party / project specific components patched with the same wrapper.
# Their label / info arrive as kwargs, so positional translation is off.
EXTERNAL_TEXT_COMPONENTS = (
    ("gradio_rangeslider", "RangeSlider"),
    ("shared.gradio.hierarchy_selector", "HierarchySelector"),
)

# toast helpers treated as functions
TOAST_FUNCTIONS = ("Info", "Warning", "Success")

# gr.Error is raised as an exception; translate its message too
ERROR_CLASS = "Error"

# static prefixes of f-string runtime messages (longest match wins)
_PREFIX_TEMPLATES = {
    "Configuration was not saved: ":
        "配置未保存：",
    "Configuration was saved, but the previous credential-store entry could not be removed: ":
        "配置已保存，但旧的凭据存储条目无法移除：",
    "Unable to schedule the Triton cache purge: ":
        "无法调度 Triton 缓存清理：",
    "Unable to find a free output filename for ":
        "无法为以下输出找到可用的文件名：",
    "Unable to find a free batch filename near ":
        "无法在以下位置附近找到可用的批量文件名：",
    "Unable to find a free continuation filename for ":
        "无法为以下输出找到可用的续算文件名：",
    "Delete completed with errors: ":
        "删除完成，但存在错误：",
}
_PREFIX_TEMPLATES = dict(sorted(_PREFIX_TEMPLATES.items(), key=lambda kv: -len(kv[0])))

# static prefixes of dynamic labels built with f-strings (longest match wins)
_TEXT_PREFIXES = {
    "Number of frames (24 frames = 1s), current duration: ": "\u5e27\u6570\uff0824 \u5e27 = 1 \u79d2\uff09\uff0c\u5f53\u524d\u65f6\u957f\uff1a",
    "Resolution Budget (MP) \u00b7 ": "\u5206\u8fa8\u7387\u9884\u7b97\uff08MP\uff09\u00b7 ",
    "Gradio cache folder: ": "Gradio \u7f13\u5b58\u76ee\u5f55\uff1a",
}
_TEXT_PREFIXES = dict(sorted(_TEXT_PREFIXES.items(), key=lambda kv: -len(kv[0])))

_LANG = "en"
_DICT = {}
_ACTIVE = False
_ORIGINAL_INITS = {}
_ORIGINAL_TOASTS = {}
_ORIGINAL_ERROR_INIT = None


def _load_dict(language: str) -> dict:
    """Load the translation dictionary for a language (empty for en)."""
    if not language or language.split("-")[0].lower() in ("en", ""):
        return {}
    path = os.path.join(_HERE, f"i18n_{language}.json")
    if not os.path.isfile(path):
        print(f"[i18n] dictionary not found, keeping English UI: {path}")
        return {}
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def t(text):
    """Translate a single string (dict lookup, then dynamic-label prefixes)."""
    if not isinstance(text, str) or not _DICT:
        return text
    hit = _DICT.get(text)
    if hit is not None:
        return hit
    for prefix, replacement in _TEXT_PREFIXES.items():
        if text.startswith(prefix):
            return replacement + text[len(prefix):]
    # strings with a leading icon / bullet ("\u2713 Apply", "\U0001f4be Save"): keep the
    # decoration, translate the words behind it.
    lead = 0
    for ch in text:
        if ch.isalnum() or "\u4e00" <= ch <= "\u9fff":
            break
        lead += 1
    if 0 < lead < len(text):
        inner = _DICT.get(text[lead:])
        if inner is not None:
            return text[:lead] + inner
    return text


def _translate_message(message):
    """Translate a toast / error message: exact then prefix-template."""
    if not isinstance(message, str) or not _DICT:
        return message
    if message in _DICT:
        return _DICT[message]
    for prefix, replacement in _PREFIX_TEMPLATES.items():
        if message.startswith(prefix):
            return replacement + message[len(prefix):]
    return message


def _translate_choices(choices):
    """Translate the visible label of (label, value) choices only.

    A plain string choice doubles as its submitted value, so translating it would
    silently change what the backend receives; those are left untouched.
    """
    if not _DICT or not isinstance(choices, (list, tuple)) or not choices:
        return choices
    result = []
    for item in choices:
        if (
            isinstance(item, (list, tuple))
            and len(item) >= 2
            and isinstance(item[0], str)
        ):
            result.append((t(item[0]),) + tuple(item[1:]))
        else:
            result.append(item)
    return result


def _patched_init(original_init, positional_text: bool, component_name=None):
    """Build a wrapped __init__ translating kwargs (and arg0 if asked)."""

    @functools.wraps(original_init)
    def wrapper(self, *args, **kwargs):
        if args and positional_text and isinstance(args[0], str):
            first = t(args[0])
            args = (first,) + args[1:]
        for key in KWARG_KEYS:
            value = kwargs.get(key)
            if isinstance(value, str):
                kwargs[key] = t(value)
        if component_name in STRING_VALUE_COMPONENTS:
            value = kwargs.get("value")
            if isinstance(value, str) and value:
                kwargs["value"] = t(value)
        if component_name in CHOICE_COMPONENTS:
            if "choices" in kwargs:
                kwargs["choices"] = _translate_choices(kwargs["choices"])
            elif args and isinstance(args[0], (list, tuple)):
                args = (_translate_choices(args[0]),) + args[1:]
        return original_init(self, *args, **kwargs)

    return wrapper


def _patched_update(original):
    """Build a wrapped gr.update() translating closed-vocabulary values."""

    @functools.wraps(original)
    def wrapper(**kwargs):
        for key in ("value", "label", "info", "placeholder"):
            value = kwargs.get(key)
            if isinstance(value, str) and value:
                kwargs[key] = t(value)
        if "choices" in kwargs:
            kwargs["choices"] = _translate_choices(kwargs["choices"])
        return original(**kwargs)

    return wrapper


def _patched_toast(original):
    """Build a wrapped toast function translating its message."""

    @functools.wraps(original)
    def wrapper(message, *args, **kwargs):
        return original(_translate_message(message), *args, **kwargs)

    return wrapper


def _install_patches():
    """Monkey-patch gradio component constructors and toast helpers."""
    global _ORIGINAL_ERROR_INIT
    import gradio as gr

    seen = set()
    for name in COMPONENT_NAMES:
        cls = getattr(gr, name, None)
        if cls is None or not inspect.isclass(cls):
            continue
        if id(cls) in seen:  # aliases such as gr.Text == gr.Textbox
            continue
        seen.add(id(cls))
        if name not in _ORIGINAL_INITS:
            _ORIGINAL_INITS[name] = cls.__init__
        positional = name in POSITIONAL_TEXT_COMPONENTS
        cls.__init__ = _patched_init(cls.__init__, positional, name)

    for module_name, cls_name in EXTERNAL_TEXT_COMPONENTS:
        try:
            module = importlib.import_module(module_name)
        except Exception:
            continue
        cls = getattr(module, cls_name, None)
        if cls is None or not inspect.isclass(cls) or id(cls) in seen:
            continue
        seen.add(id(cls))
        key = "%s.%s" % (module_name, cls_name)
        if key not in _ORIGINAL_INITS:
            _ORIGINAL_INITS[key] = cls.__init__
        cls.__init__ = _patched_init(cls.__init__, False, cls_name)

    for name in TOAST_FUNCTIONS:
        fn = getattr(gr, name, None)
        if fn is None or not callable(fn) or inspect.isclass(fn):
            continue
        if name not in _ORIGINAL_TOASTS:
            _ORIGINAL_TOASTS[name] = fn
        setattr(gr, name, _patched_toast(fn))

    update_fn = getattr(gr, "update", None)
    if callable(update_fn) and not inspect.isclass(update_fn):
        if "update" not in _ORIGINAL_TOASTS:
            _ORIGINAL_TOASTS["update"] = update_fn
        gr.update = _patched_update(update_fn)

    error_cls = getattr(gr, ERROR_CLASS, None)
    if inspect.isclass(error_cls):
        original_init = error_cls.__init__
        if _ORIGINAL_ERROR_INIT is None:
            _ORIGINAL_ERROR_INIT = original_init

        @functools.wraps(original_init)
        def error_wrapper(self, message, *args, **kwargs):
            return original_init(self, _translate_message(message), *args, **kwargs)

        error_cls.__init__ = error_wrapper


def _uninstall_patches():
    """Restore the original gradio constructors and helpers."""
    import gradio as gr

    for name, original in _ORIGINAL_INITS.items():
        if "." in name:
            module_name, cls_name = name.split(".", 1)
            try:
                cls = getattr(importlib.import_module(module_name), cls_name, None)
            except Exception:
                cls = None
        else:
            cls = getattr(gr, name, None)
        if cls is not None:
            cls.__init__ = original
    for name, original in _ORIGINAL_TOASTS.items():
        setattr(gr, name, original)
    if _ORIGINAL_ERROR_INIT is not None:
        error_cls = getattr(gr, ERROR_CLASS, None)
        if error_cls is not None:
            error_cls.__init__ = _ORIGINAL_ERROR_INIT


def activate(language: str = "en") -> None:
    """Activate a UI language (call once at startup, before Blocks)."""
    global _LANG, _DICT, _ACTIVE
    _LANG = language or "en"
    _DICT = _load_dict(_LANG)
    if not _DICT:
        # English (or unknown language): make sure no patches stay active.
        if _ACTIVE:
            _uninstall_patches()
            _ACTIVE = False
        return
    if not _ACTIVE:
        _install_patches()
        _ACTIVE = True


def current_language() -> str:
    return _LANG


def is_active() -> bool:
    return bool(_DICT) and _ACTIVE
