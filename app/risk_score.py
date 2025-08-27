import random, time

_last_score = None
_last_time = 0

def calculate_risk_score():
    global _last_score, _last_time
    if time.time() - _last_time > 60:  # refresh every 60 seconds
        _last_score = random.randint(30, 95)
        _last_time = time.time()
    return _last_score
