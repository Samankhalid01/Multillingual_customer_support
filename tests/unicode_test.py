from src.utils import log_error

try:
    raise Exception("یہ ایک اردو پیغام ہے — test")
except Exception as e:
    log_error("Unicode test error", e)

print("Test script completed.")
