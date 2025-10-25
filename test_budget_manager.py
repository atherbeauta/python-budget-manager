# test_budget_manager.py
import budget_manager as bm

def test_add_income_and_total():
    bm.budget_data["income"].clear()
    bm.add_income(500, "Job")
    bm.add_income(200, "Gift")
    assert bm.calculate_total_income() == 700
    assert isinstance(bm.budget_data["income"], list)

def test_add_expense_and_balance():
    bm.budget_data["expenses"].clear()
    bm.add_expense(300, "Rent")
    bm.add_expense(50, "Food")
    total_expenses = bm.calculate_total_expenses()
    assert total_expenses == 350
    assert bm.calculate_balance() == 700 - 350  # Based on previous test
