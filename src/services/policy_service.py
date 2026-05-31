from datetime import date

def calculate_policy_status(expiration_date):

    today = date.today()

    delta = (expiration_date - today).days

    if 0 <= delta <= 7:
        return "expiring_soon"

    if delta < 0 and abs(delta) <= 30:
        return "grace_period"

    if delta < -30:
        return "lost"

    return "active"
