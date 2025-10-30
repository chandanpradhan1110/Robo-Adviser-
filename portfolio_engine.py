def get_portfolio_allocation(risk_score):
    if risk_score <= 3:
        return {"ETFs": 40, "Sukuk": 60}
    elif risk_score <= 6:
        return {"ETFs": 50, "Crypto": 20, "Sukuk": 30}
    else:
        return {"ETFs": 40, "Crypto": 40, "Saudi Stocks": 20}