from datetime import date, timedelta

from src.services.policy_service import calculate_policy_status


# Póliza vencida hace 5 días
def test_policy_in_grace_period():

    expiration_date = date.today() - timedelta(days=5)

    status = calculate_policy_status(expiration_date)

    assert status == "grace_period"


# Póliza vencida hace 35 días
def test_policy_lost():

    expiration_date = date.today() - timedelta(days=35)

    status = calculate_policy_status(expiration_date)

    assert status == "lost"


# Póliza próxima a vencer
def test_policy_expiring_soon():

    expiration_date = date.today() + timedelta(days=3)

    status = calculate_policy_status(expiration_date)

    assert status == "expiring_soon"
