expenses = {}
item1 = input("Enter expense: ")
cost1 = float(input("Enter cost: "))
item2 = input("Enter expense: ")
cost2 = float(input("Enter cost: "))
item3 = input("Enter expense: ")
cost3 = float(input("Enter cost: "))
additem = input("Enter Additional expense: ")
costitem = float(input("Enter cost: "))
expenses[item1] = cost1
expenses[item2] = cost2
expenses[item3] = cost3
expenses[additem] = costitem
pop = input("what item would you like removed: ")
expenses.pop(pop)
int_expenses = expenses.values()
print("-------- Expense Report ---------")
print(expenses)
print("Total: ", sum(int_expenses))
print("Average: ", round(sum(int_expenses) / len(int_expenses), 2))
print("Highest: ", max(int_expenses))
print("Lowest: ", min(int_expenses))
print("Number of Expenses: ", len(int_expenses))
