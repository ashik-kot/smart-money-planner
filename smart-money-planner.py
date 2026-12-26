# Money Smart Planner
# A simple Python program to calculate income, savings, goal, and loan EMI

# Get user name
name = input("Enter Your name: ")
print("=" * 6)

# --- Weekly Income Calculation ---
earn_per_hour = int(input("Enter Rate Per Hour ($): "))
work_per_week = float(input("Enter work per week (hour): "))
weekly_gross_earning = earn_per_hour * work_per_week

# Deduct platform fee
platform_fee = float(input("Enter platform fee (%): "))
total_fee = weekly_gross_earning * platform_fee / 100
net_earning = weekly_gross_earning - total_fee

# Convert monthly income from USD to BDT
dollar_rate = float(input("Enter Dollar rate: "))
monthly_revenue = net_earning * 4 * dollar_rate

# --- Monthly Expense and Saving Calculation ---
monthly_expense = int(input("Enter monthly expense (taka): "))
monthly_saving = monthly_revenue - monthly_expense
saving_rate = (monthly_saving / monthly_revenue) * 100

# --- Goal Calculation ---
goal = input("Enter your Goal name: ")
goal_cost = int(input("Enter Goal price: "))
month_needed = float(goal_cost / monthly_saving)

# --- Loan EMI Calculation ---
P = float(input("Loan Amount (taka): "))
annual_rate = float(input("Annual Interest (%): "))
years = float(input("Years of pay: "))
r = annual_rate / 12 / 100  # Monthly interest rate
n = years * 12              # Total number of monthly payments
emi = P * r * (1 + r) ** n / ((1 + r) ** n - 1)
total_payable = emi * n
total_interest = total_payable - P

print(f"{'='*10} Money Smart Planner {'='*10}")
print("=" * 50)

# --- Display Income Report ---
print("Authors Name:", name)
print("=" * 20)
print("Income")
print("=" * 6)
print("Weekly Gross Earning ($):", weekly_gross_earning)
print("Weekly Total Fee ($):", total_fee)
print("Weekly Net Earning ($):", net_earning)
print("Monthly Earn ($):", net_earning * 4)
print("Monthly Net Income (BDT):", monthly_revenue)
print("=" * 30)

# --- Display Saving Report ---
print("Saving")
print("=" * 6)
print("Monthly Expense:", monthly_expense)
print("Monthly Saving:", monthly_saving)
print("Monthly Saving Ratio:", saving_rate)
print("Saving Rate is 20%+?:", saving_rate >= 20)
print("=" * 30)

# --- Display Goal Report ---
print("Goal")
print("=" * 6)
print("Your goal is buy:", goal)
print("Your goal price:", goal_cost)
print("Month need to achieve:", month_needed)
print(f"Reachable in 6 month?: {monthly_saving * 6 >= goal_cost}")
print("=" * 30)

# --- Display Loan Report ---
print("Loan")
print("=" * 6)
print(f"Monthly EMI (BDT): {emi:,.2f}")
print(f"Total payable (BDT): {total_payable:,.2f}")
print(f"Total interest (BDT): {total_interest:,.2f}")
print(f"EMI within 40% of income? {emi <= monthly_revenue * 40 / 100}")
print(f"Safe to take loan? {emi <= monthly_revenue * 40 / 100 and monthly_saving >= monthly_revenue * 40 / 100}")