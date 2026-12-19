# 🍪 CookieChat

A web page that imitates an **AI chat in the style of Cookie Run**: pick (or create) a Cookie, write to it, and it answers you with its own personality. Everything lives in a single HTML page: no installation and no server needed.

> ⚠️ **This is a fan-made, non-profit project.** It was created by **House Cookie** and is **not official**: it is not affiliated with, sponsored by, or endorsed by Devsisters or Cookie Run. Cookie Run and all of its characters, names and images belong to their respective owners.

## 📸 Screenshots

| | |
|---|---|
| ![Welcome](screenshots/01-welcome.png) | ![Home](screenshots/02-home.png) |
| ![Settings](screenshots/03-settings.png) | ![Language](screenshots/04-language.png) |
| ![Chat: Private](screenshots/05-chat-private.png) | ![Chat: Characters](screenshots/06-chat-characters.png) |
| ![Personality](screenshots/07-personality.png) | ![Chat room](screenshots/08-chat-room.png) |
| ![Customize](screenshots/09-customize.png) | ![AI settings](screenshots/10-ai-settings.png) |

## ✨ Features

- **Phone-style home screen** with a customizable wallpaper, a clock and apps: Home, Chat, Settings and Customize.
- **Real AI chat**: connect your own model, in the cloud (any OpenAI-compatible API) or locally with **llama.cpp**.
- **Chat room** with the animated character, chat bubbles, Cookie Run emojis, image sending and a button to restart the conversation.
- **History in "Private"**: one conversation per character, saved in your browser, so you can pick it up again whenever you want.
- **Personality per character** (the ⚙ gear in the "Characters" tab): write how the character is and how it talks, and the AI uses it when replying. No character limit.
- **Customize**: create your own Cookies (name, image and background), use your MyCookie, and choose from a catalog of more than 580 Cookies.
- **Optional vision**: if your model can see images, it receives your emojis as images and the character can also send you emojis.
- **14 languages**: Spanish, English, German, Portuguese, Russian, Korean, Chinese, Thai, Vietnamese, French, Italian, Japanese, Indonesian and Turkish.
- **Settings**: change the wallpaper (and reset it whenever you want), the page language and the **chat bubble colors** (yours and the character's) with a live preview, a color palette, quick swatches and custom hex codes.
- **Optional custom font** through `font.ttf`.

## 🚀 How to use it

1. Download or clone this repository.
2. Open **`index.html`** in your browser (Chrome, Edge, Firefox…). No installation required.
3. Go to **Customize → AI settings** and choose:
   - **Cloud (API)**: enter your provider's base URL (for example `https://api.your-provider.com/v1`), your API key if it requires one, and the model. **Show models** lists the models your API offers.
   - **Local (llama.cpp)**: start `llama-server` (by default at `http://localhost:8080/v1`) and select the model.
4. In **Chat → Characters**, tap the ⚙ gear of a character and write its **personality** (you cannot chat with a character that has none).
5. Tap **Chat** and start talking!

### If you get "Failed to fetch" (CORS)

Some APIs block requests made from a page opened as a file. For those cases a tiny local proxy is included (it only uses Python's standard library):

- **Windows**: double-click **`run_proxy.bat`** and keep the window open.
- **Other systems**: run `python proxy.py`.

Then turn on **"Use local proxy"** in AI settings. The proxy only listens on your own computer (`127.0.0.1`) and forwards the request to the URL you configured.

## 🔒 Privacy

There is no server and there are no accounts. Your conversations, personalities and settings (including the API key) are stored **only in your browser** (`localStorage`) and are sent only to the API you configure. If you clear your browser data, they are deleted as well.

## 📁 Files

| File | What it is for |
|---|---|
| `index.html` | The whole application (HTML, CSS and JavaScript). |
| `fondo.png`, `defaultbg.png` | Default wallpaper and the predefined background when creating a Cookie. |
| `yo.png`, `icon.png` | Example character and icon (House Cookie). |
| `oc.png`, `iconoc.png` | MyCookie character and icon. |
| `favicon.ico` | Browser tab icon. |
| `font.ttf` | Custom font (optional: if it is missing, the system font is used). |
| `proxy.py`, `run_proxy.bat` | Local proxy to avoid the CORS error. |
| `characters/`, `icons/`, `backgrounds/` | Folders for your own character images, icons and backgrounds. |
| `screenshots/` | Screenshots used in this README. |

## ⚠️ Disclaimer

CookieChat is a fan project, made without any profit motive, and it is **not an official product**. Cookie Run is a trademark of Devsisters Corp. The names and images in the catalog belong to their owners and are shown for fan purposes only. If you are a rights holder and want something removed, please open an issue.

Made with 🍪 by **House Cookie**.
