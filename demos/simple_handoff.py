"""Minimal multi-agent handoff demo for client walkthroughs."""

def market_agent(query: str) -> str:
    return f"Market summary for {query}: moderate volatility."

def risk_agent(query: str, market_summary: str) -> str:
    return f"Risk assessment based on {market_summary}: within policy."

def supervisor(query: str) -> dict:
    print(f"Supervisor received: {query}")
    market = market_agent(query)
    print(f"Handoff to MarketAgent → {market}")
    risk = risk_agent(query, market)
    print(f"Handoff to RiskAgent → {risk}")
    return {"market": market, "risk": risk, "recommendation": "Proceed with human review"}

if __name__ == "__main__":
    result = supervisor("Review position in ABC Corp")
    print("\nFinal:", result)
