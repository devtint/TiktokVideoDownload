# TikTok Video Downloader 🎵

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

A powerful, premium-style TikTok video downloader that fetches videos **without watermarks**. 
Built with Python, it features a modern terminal UI and a metadata-smart naming system.

---

## ✨ Features

- **🚫 No Watermark**: Downloads the original clean video file.
- **🏷️ Smart Metadata**: Automatically detects the **Creator Name** and **Video Description** to name your files (e.g., `CreatorName - VideoTitle.mp4`).
- **📊 Interactive UI**: Beautiful terminal interface using `rich` library with real-time download progress bars, speed, and size indicators.
- **💾 Download History**: Keeps a local `download_history.txt` database to prevent accidentally downloading the same video twice.
- **🚀 High Speed**: Direct CDN downloading for maximum speed.
- **📦 Portable**: Can be built into a standalone `.exe` file (no Python required).

---

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/devtint/TiktokVideoDownload.git
cd TiktokVideoDownload
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Run the Script
Simply run the main script:
```bash
python main.py
```

### How to use
1. The tool will launch with a beautiful CLI dashboard.
2. **Paste** your TikTok link when prompted (e.g., `https://vt.tiktok.com/...` or `https://www.tiktok.com/@user/video/...`).
3. The tool will:
   - Connect to the server
   - Fetch the clean video
   - Display the author and description
   - Download it to your current folder
4. To exit, simply type `q` and press Enter.

---

## ℹ️ Technical Details & 3rd Party Usage

This tool acts as an automation client for the **ssstik.io** service. 

*   **Logic**: It mimics a browser request to `ssstik.io`, extracts the hidden auth tokens (`s_tt`), and retrieves the protected download links.
*   **Disclaimer**: This project is not affiliated with, endorsed by, or connected to TikTok or ssstik.io. It is a proof-of-concept for web scraping and automation.
*   **Reliability**: Since it relies on a 3rd party service, changes to their website structure may temporarily break the script until it is updated.

---

## 📦 Building Standalone (.exe)

If you want to create a portable executable file to run on computers without Python:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller pyinstaller-hooks-contrib
   ```
2. Build command:
   ```bash
   pyinstaller --onefile --name "TikTokDownloader" --collect-all rich main.py
   ```
3. Find your `.exe` in the `dist/` folder.

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

<div align="center">
  <b>Developed by <a href="https://github.com/devtint">@devtint</a></b>
</div>
