# Dynamic Murabaha Pricing & Risk-Based Margin Engine

def calculate_murabaha_pricing(monthly_income, existing_debts, credit_score, requested_amount, tenure_months):
    # 1. Calculate Debt-to-Income (DTI) Ratio
    monthly_dti = (existing_debts / monthly_income) * 100
    
    # 2. Dynamic Base Profit Rate Assignment based on Credit Score & DTI
    if credit_score >= 750 and monthly_dti <= 30:
        base_rate = 0.035  # Low Risk: 3.5%
        risk_category = "Low Risk (Tier 1)"
    elif credit_score >= 650 and monthly_dti <= 45:
        base_rate = 0.050  # Medium Risk: 5.0%
        risk_category = "Moderate Risk (Tier 2)"
    elif credit_score >= 580 and monthly_dti <= 50:
        base_rate = 0.075  # High Risk: 7.5%
        risk_category = "High Risk (Tier 3)"
    else:
        return {"status": "Rejected", "reason": "DTI or Credit Score beyond risk policy limits."}
    
    # 3. Financial Computations
    tenure_years = tenure_months / 12.0
    total_profit = requested_amount * base_rate * tenure_years
    total_payable = requested_amount + total_profit
    monthly_installment = total_payable / tenure_months
    
    return {
        "status": "Approved",
        "risk_tier": risk_category,
        "applied_profit_rate": f"{base_rate * 100:.2f}%",
        "total_profit": total_profit,
        "total_payable": total_payable,
        "monthly_installment": monthly_installment
    }

# Interactive Demo
if __name__ == "__main__":
    print("=== Dynamic Murabaha Pricing Engine ===")
    income = float(input("Enter Monthly Income (QAR): "))
    debts = float(input("Enter Existing Monthly Debts (QAR): "))
    score = int(input("Enter Credit Score (300-850): "))
    amount = float(input("Enter Finance Amount Requested: "))
    months = int(input("Enter Financing Tenure (Months): "))
    
    result = calculate_murabaha_pricing(income, debts, score, amount, months)
    
    print("\n--- Pricing Assessment Result ---")
    for key, value in result.items():
        print(f"{key.replace('_', ' ').title()}: {value}")