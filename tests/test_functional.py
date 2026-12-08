import pytest

from src.manager import Manager
from src.models import Bill, Parameters


def test_tenants_settlements_sum_equals_apartment_costs():
    manager = Manager(Parameters())

    apartment_costs = manager.get_apartment_costs('apart-polanka', 2025, 1)
    apartment_settlement = manager.get_settlement('apart-polanka', 2025, 1)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)

    total_tenants_due = sum(ts.total_due_pln for ts in tenants_settlements)

    assert total_tenants_due == pytest.approx(apartment_costs)
    assert total_tenants_due == pytest.approx(apartment_settlement.total_due_pln)


def test_tenants_settlements_sum_with_1000_pln_cost():
    manager = Manager(Parameters())
    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2025-03-15',
        settlement_year=2025,
        settlement_month=2,
        amount_pln=1000.0,
        type='rent'
    ))

    apartment_costs = manager.get_apartment_costs('apart-polanka', 2025, 2)
    apartment_settlement = manager.get_settlement('apart-polanka', 2025, 2)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)

    total_tenants_due = sum(ts.total_due_pln for ts in tenants_settlements)

    assert apartment_costs == 1000.0
    assert total_tenants_due == pytest.approx(apartment_costs)
    assert total_tenants_due == pytest.approx(apartment_settlement.total_due_pln)