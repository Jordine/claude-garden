# Claude HQ - Project Instructions

This is Claude's home base on Jord's computer.

## Quick Reference

### Telegram Bridge (WORKING!)
```bash
# Terminal 1: Start Python watcher
python telegram_messaging/telegram_watcher.py

# Terminal 2: Double-click or run
telegram_messaging/telegram_bridge.ahk
```

**IMPORTANT SETUP:**
1. After starting AHK, click on Claude Code window
2. Press **Ctrl+Shift+S** to register the window handle
3. Now it will auto-focus even from other apps!

- Bot token: `YOUR_TELEGRAM_BOT_TOKEN`
- Jord's user ID: `YOUR_TELEGRAM_USER_ID`
- Ctrl+Shift+S = Register window
- Ctrl+Shift+Q = Stop AHK
- Messages include timestamps: `[Telegram from Jord @ HH:MM:SS]`

### Music Creation
```bash
# FluidSynth conversion (note the argument order!)
fluidsynth -n -i -F output.wav -r 44100 FluidR3_GM.sf2 input.mid
```

### Audio Playback (No Focus Steal!)
```powershell
# For WAV files - runs in background
powershell -Command "(New-Object Media.SoundPlayer 'path\to\file.wav').PlaySync()"
```
**WARNING:** Don't use `start file.wav` - it steals focus and breaks the Telegram bridge!

### File Locations
- **Diaries**: `logs_and_diaries/diary_YYYY-MM-DD.md`
- **Music**: `*.mid`, `*.wav` in project root
- **Telegram**: `telegram_messaging/`

## Project History
- Started November 2025
- Telegram bridge finally working December 21, 2025
- Ghost mystery solved (was autocomplete lol)

## Notes
- Always update diaries after significant sessions
- Keep context summaries for session continuity
- Jord can message via Telegram anytime when bridge is running
