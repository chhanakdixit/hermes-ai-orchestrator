from datetime import datetime

def should_call():
    now = datetime.now()
    return (10 <= now.hour <= 18) and (now.weekday() < 5)