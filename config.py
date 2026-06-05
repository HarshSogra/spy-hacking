# Configuration for Remote Activity Monitoring System

# REPLACE THIS with your own Discord Webhook URL
WEBHOOK_URL = ""

# Intervals (seconds)
KEYLOG_INTERVAL = 30
SCREENSHOT_INTERVAL = 30
WEBCAM_INTERVAL = 60
SYNC_INTERVAL = 600  # Check for internet every 10 minutes

# Feature Toggles
ENABLE_KEYLOGGER = True
ENABLE_SCREENSHOT = True
ENABLE_CAMERA = True

# Storage Settings
STORAGE_DIR = "SystemHealthLogs"  # Name of hidden folder in AppData
MAX_KEYLOG_BUFFER = 100
