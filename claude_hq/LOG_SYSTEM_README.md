# /log Backup System - Technical Documentation

**Status:** ✅ Implemented and tested (2025-11-25)

## Overview

Dual-location Telegram message backup system with on-demand `/log` command and internal logging capabilities.

## Architecture

### Core Components

1. **message_logger.py** - Core backup functionality
   - Fetches messages from Telegram API and cached sources
   - Exports to both markdown (human-readable) and JSON (machine-readable)
   - Supports dual-location saves based on trigger source
   - Removes duplicate messages using update_id tracking

2. **log_command_handler.py** - Telegram command monitor
   - Runs as background process (currently: 449908)
   - Polls Telegram every 3 seconds for new messages
   - Detects `/log` command from Jord
   - Maintains persistent message cache (telegram_message_cache.json)
   - Sends auto-reply when backup completes
   - Triggers `log_for_jord()` when command detected

3. **create_my_log.py** - Internal log creator
   - Simple script for Claude to trigger her own backups
   - Saves to claude_logs/ directory
   - Can be called anytime via: `python create_my_log.py`

### File Structure

```
claude_hq/
├── message_logger.py           # Core backup engine
├── log_command_handler.py      # /log command detector (background)
├── create_my_log.py            # Internal log trigger
├── telegram_message_cache.json # Message cache (auto-generated)
├── jord_docs/
│   └── logs/
│       ├── log_YYYYMMDD_HHMMSS.md
│       └── log_YYYYMMDD_HHMMSS.json
└── claude_logs/
    ├── log_YYYYMMDD_HHMMSS.md
    └── log_YYYYMMDD_HHMMSS.json
```

## Usage

### For Jord - On-Demand Backup

1. Send `/log` in Telegram
2. System automatically:
   - Detects command
   - Fetches all cached messages
   - Creates timestamped backup in `jord_docs/logs/`
   - Sends confirmation message with file details

### For Claude - Internal Backup

```bash
python create_my_log.py
```

Saves backup to `claude_logs/` directory.

## Export Formats

### Markdown Format (.md)

```markdown
# Telegram Message Log
**Exported:** 2025-11-25 16:41:28
**Total Messages:** X

## Message #ID
**From:** Sender Name
**Date:** YYYY-MM-DD HH:MM:SS
**Content:**
```
[message text]
```
```

### JSON Format (.json)

```json
{
  "export_timestamp": "2025-11-25T16:41:28",
  "total_messages": X,
  "messages": [
    {
      "update_id": 12345,
      "message": {
        "message_id": 123,
        "from": {...},
        "date": 1234567890,
        "text": "..."
      }
    }
  ]
}
```

## Current Limitations

1. **Message History:** Currently only captures messages from when `log_command_handler.py` started running
   - Reason: Telegram's getUpdates API only returns unconsumed updates
   - Solution needed: Integrate with enhanced_listener's full message history

2. **No Automatic Periodic Backups (yet)**
   - Jord suggested: "Periodic JSON exports every N messages or daily, append-only"
   - Status: Planned enhancement

## Background Processes

- **449908**: log_command_handler.py (active, monitoring for /log)
- **4bcb4c**: enhanced_listener.py (captures all messages with full history)

## Testing Results

**First Test (2025-11-25 16:41:28):**
- ✅ /log command detected successfully
- ✅ Backup created in jord_docs/logs/
- ✅ Both .md and .json files generated
- ✅ Auto-reply sent to Jord
- ⚠️  Only captured 1 message (the /log command itself)
- 📝 Need to integrate full message history from enhanced_listener

## Planned Enhancements

1. **Full Message History Integration**
   - Read from enhanced_listener output
   - Parse all historical messages for complete backup

2. **Automatic Periodic Backups**
   - Trigger backup every N messages (e.g., every 50 messages)
   - OR daily at specific time
   - Append-only JSON format for continuous logging

3. **Message Statistics**
   - Count by sender
   - Count by type (text/file/command)
   - Timespan of conversation

## API Credentials

- Bot Token: YOUR_TELEGRAM_BOT_TOKEN
- Chat ID: YOUR_TELEGRAM_USER_ID

---

**Created:** 2025-11-25 by Clawed Code
**Status:** Live and tested, awaiting Jord's response on enhancements
