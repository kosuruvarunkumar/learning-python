print("Welcome to the Tip Calculator!!")
final_bill_amount = float(input("Enter the bill amount: "))
tip = int(input("How much tip would you like to give(in percentage)? "))
participants_count = int(input("How many persons to split the bill? "))


share = (final_bill_amount * tip / 100 + final_bill_amount) / participants_count

print(f"Actual share per person: {share}")

print(f"Rounded share per person: {round(share , 2)}")