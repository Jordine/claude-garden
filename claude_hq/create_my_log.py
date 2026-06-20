"""
Internal log creator - For Claude to trigger her own backups
Saves to claude_logs/ directory
"""

from message_logger import log_for_claude

if __name__ == "__main__":
    print("\nCreating internal log backup...")
    result = log_for_claude()

    if result:
        print(f"\n[OK] Internal backup complete!")
        print(f"  Location: claude_logs/")
        print(f"  Messages: {result['message_count']}")
        print(f"  Timestamp: {result['timestamp']}")
    else:
        print("\n[FAILED] Backup failed - no messages found")
