# Claude Code 24/7 Telegram Bot

Run actual Claude Code on your laptop, controllable via Telegram.

This spawns real Claude Code (with file editing, bash, etc.) - not just API chat.

## Quick Setup

### 1. Prerequisites
- Claude Code CLI installed: `npm install -g @anthropic-ai/claude-code`
- Python 3.8+

### 2. Create a Telegram Bot
1. Message [@BotFather](https://t.me/BotFather) on Telegram
2. Send `/newbot`, follow prompts, copy the token

### 3. Get Your User ID
1. Message [@userinfobot](https://t.me/userinfobot)
2. Copy your user ID

### 4. Configure
Edit `config.py`:
```python
TELEGRAM_BOT_TOKEN = "your-bot-token"
ALLOWED_USER_IDS = [your_user_id]
WORKING_DIRECTORY = "C:/Users/Admin/Downloads"
```

### 5. Install & Run
```bash
pip install -r requirements.txt
python bot.py
```

## Usage

From Telegram, just send messages like:
- "create a python script that downloads youtube videos"
- "fix the bug in bot.py"
- "what files are in my downloads folder"

Commands:
- `/run <task>` - Run Claude Code task
- `/status` - Check if running
- `/abort` - Stop current task
- `/shell <cmd>` - Direct shell command

## Running 24/7 on Windows

### Option 1: Batch file at startup
Create `start_bot.bat`:
```batch
@echo off
cd C:\Users\Admin\Downloads\claude_247_setup
python bot.py
```
Add to shell:startup folder (Win+R, `shell:startup`)

### Option 2: Task Scheduler
1. Open Task Scheduler
2. Create Basic Task > Run at startup
3. Action: Start program > python.exe
4. Arguments: bot.py
5. Start in: C:\Users\Admin\Downloads\claude_247_setup

## Files
- `bot.py` - Telegram bot that spawns Claude Code
- `config.py` - Your tokens and settings
- `requirements.txt` - Python dependencies
