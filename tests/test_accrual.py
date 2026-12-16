def test_accrue():
    from yield_vault.accrual import accrue
    assert accrue(100, 0.1) == 110
