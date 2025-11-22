import json
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

class PersonalFinanceManager:
    def __init__(self, data_file="financial_data.json"):
        self.data_file = data_file
        self.transactions = self.load_data()
        
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as file:
                return json.load(file)
        return {"income": [], "expenses": []}
    
    def save_data(self):
        with open(self.data_file, 'w') as file:
            json.dump(self.transactions, file, indent=4)
    
    def add_income(self, amount, source, category="Salary", date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        income_record = {
            "amount": float(amount),
            "source": source,
            "category": category,
            "date": date
        }
        
        self.transactions["income"].append(income_record)
        self.save_data()
        print(f"✅ Income of ${amount} from {source} added successfully!")
    
    def add_expense(self, amount, description, category="Other", date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        expense_record = {
            "amount": float(amount),
            "description": description,
            "category": category,
            "date": date
        }
        
        self.transactions["expenses"].append(expense_record)
        self.save_data()
        print(f"✅ Expense of ${amount} for {description} added successfully!")
    
    def get_balance(self):
        total_income = sum(item["amount"] for item in self.transactions["income"])
        total_expenses = sum(item["amount"] for item in self.transactions["expenses"])
        return total_income - total_expenses
    
    def get_monthly_summary(self, month=None, year=None):
        if month is None:
            month = datetime.now().month
        if year is None:
            year = datetime.now().year
        
        monthly_income = [
            item for item in self.transactions["income"]
            if datetime.strptime(item["date"], "%Y-%m-%d").month == month
            and datetime.strptime(item["date"], "%Y-%m-%d").year == year
        ]
        
        monthly_expenses = [
            item for item in self.transactions["expenses"]
            if datetime.strptime(item["date"], "%Y-%m-%d").month == month
            and datetime.strptime(item["date"], "%Y-%m-%d").year == year
        ]
        
        total_income = sum(item["amount"] for item in monthly_income)
        total_expenses = sum(item["amount"] for item in monthly_expenses)
        
        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "savings": total_income - total_expenses,
            "income_count": len(monthly_income),
            "expense_count": len(monthly_expenses)
        }
    
    def spending_by_category(self):
        categories = {}
        for expense in self.transactions["expenses"]:
            category = expense["category"]
            amount = expense["amount"]
            categories[category] = categories.get(category, 0) + amount
        return categories
    
    def generate_report(self):
        balance = self.get_balance()
        monthly_summary = self.get_monthly_summary()
        spending_categories = self.spending_by_category()
        
        print("\n" + "="*50)
        print("         PERSONAL FINANCE REPORT")
        print("="*50)
        print(f"Current Balance: ${balance:.2f}")
        print(f"Total Income Records: {len(self.transactions['income'])}")
        print(f"Total Expense Records: {len(self.transactions['expenses'])}")
        
        print(f"\n--- This Month's Summary ---")
        print(f"Income: ${monthly_summary['total_income']:.2f}")
        print(f"Expenses: ${monthly_summary['total_expenses']:.2f}")
        print(f"Savings: ${monthly_summary['savings']:.2f}")
        
        print(f"\n--- Spending by Category ---")
        for category, amount in spending_categories.items():
            print(f"{category}: ${amount:.2f}")
        
        self.create_spending_chart()
    
    def create_spending_chart(self):
        spending_categories = self.spending_by_category()
        
        if not spending_categories:
            print("No expense data available for chart.")
            return
        
        categories = list(spending_categories.keys())
        amounts = list(spending_categories.values())
        
        plt.figure(figsize=(10, 6))
        plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=90)
        plt.title('Spending by Category')
        plt.axis('equal')
        plt.tight_layout()
        plt.savefig('spending_chart.png')
        print("📊 Spending chart saved as 'spending_chart.png'")
    
    def export_to_csv(self):
        if self.transactions["income"]:
            income_df = pd.DataFrame(self.transactions["income"])
            income_df.to_csv('income_data.csv', index=False)
            print("💾 Income data exported to 'income_data.csv'")
        
        if self.transactions["expenses"]:
            expense_df = pd.DataFrame(self.transactions["expenses"])
            expense_df.to_csv('expense_data.csv', index=False)
            print("💾 Expense data exported to 'expense_data.csv'")

def main():
    manager = PersonalFinanceManager()
    
    while True:
        print("\n" + "="*40)
        print("    PERSONAL FINANCE MANAGER")
        print("="*40)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Current Balance")
        print("4. Generate Full Report")
        print("5. View Monthly Summary")
        print("6. Export to CSV")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            amount = float(input("Enter income amount: $"))
            source = input("Enter income source: ")
            category = input("Enter category (default: Salary): ") or "Salary"
            manager.add_income(amount, source, category)
            
        elif choice == '2':
            amount = float(input("Enter expense amount: $"))
            description = input("Enter expense description: ")
            category = input("Enter category (default: Other): ") or "Other"
            manager.add_expense(amount, description, category)
            
        elif choice == '3':
            balance = manager.get_balance()
            print(f"\n💰 Current Balance: ${balance:.2f}")
            
        elif choice == '4':
            manager.generate_report()
            
        elif choice == '5':
            month = input("Enter month (1-12, default current): ")
            year = input("Enter year (default current): ")
            
            month = int(month) if month else None
            year = int(year) if year else None
            
            summary = manager.get_monthly_summary(month, year)
            print(f"\n--- Monthly Summary ---")
            print(f"Income: ${summary['total_income']:.2f}")
            print(f"Expenses: ${summary['total_expenses']:.2f}")
            print(f"Savings: ${summary['savings']:.2f}")
            
        elif choice == '6':
            manager.export_to_csv()
            
        elif choice == '7':
            print("Thank you for using Personal Finance Manager! 👋")
            break
            
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()