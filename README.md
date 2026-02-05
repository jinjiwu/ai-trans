# ai-trans

Cross-platform clipboard-based translator.

## Features
- Translate selected text via primary selection (Wayland/X11).
- Engines: OpenAI, Google Cloud Translate, Tencent Cloud Translate (official APIs), Google Web (unofficial).
- Output: system notification + optional clipboard overwrite.
- Config in TOML, stored in platform standard locations.

## Quick start
1. Create config:
   - Run `ai-trans config path` and edit the file.
2. Manual translate:
   - Select text, then run `ai-trans translate` (uses selection and notification only)
3. Diagnose environment:
   - `ai-trans doctor`

## Notes
- The app reads the primary selection (Wayland/X11). Install `wl-clipboard` or `xclip`/`xsel` if needed.
- Provide API credentials in the config file.
