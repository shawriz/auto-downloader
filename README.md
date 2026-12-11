<p align="center"><img src="assets/banner.svg" width="100%" alt="Auto Downloader banner"></p>

<h1 align="center">⬇️ Auto Downloader</h1>

<p align="center"><b>A small Python bot that clicks through annoying file-host download pages for you — it finds the buttons on screen by image matching and clicks them in order.</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/PyAutoGUI-screen%20automation-success">
  <img src="https://img.shields.io/badge/OpenCV-image%20matching-5C3EE8?logo=opencv&logoColor=white">
</p>

---

## ✨ How it works

1. You keep the download page open in your browser.
2. The script looks for button pictures from the `image/` folder on your screen (**Free Download → Continue → Start Download → Cloud Download** …).
3. When it finds one, it clicks it, and closes any pop-up **X** that gets in the way.
4. Works for hosts like Streamtape and Upfiles — add a new screenshot to `image/` to support another button.

🛑 **Emergency stop:** push the mouse hard into any corner of the screen (PyAutoGUI failsafe).

## 🚀 Run

```bash
pip install pyautogui pyperclip opencv-python pillow
python downloader.py
```

## 📁 Files

| File | Purpose |
|---|---|
| `downloader.py` | The bot |
| `image/*.png` | Button templates it searches for |

---
<p align="center">Made by <a href="https://github.com/shawriz">Shawan Ahmed Rizve</a> 🇧🇩</p>
