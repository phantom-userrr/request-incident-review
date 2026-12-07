"""Editable Task 1: event context is already generated once per request."""
import json


def format_event(event):
    return json.dumps({
        "timestamp": event["timestamp"],
        "level": event["level"],
        "request_id": event["request_id"],
        "message": event["message"],
    }, separators=(",", ":"))
