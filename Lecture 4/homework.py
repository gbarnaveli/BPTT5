###########################
# Task 1
###########################

# user_age = int(input("Please enter your age: "))

# if user_age < 0:
#     print("Invalid age entered")
# elif user_age < 5:
#     print("Your ticket price is $0")
# elif 5 <= user_age <= 12:
#     print("Your ticket price is $8")
# elif 13 <= user_age <= 64:
#     print("Your ticket price is $15")
# else: 
#     print("Your ticket price is $10")



###########################
# Task 2
###########################

# cart_total = float(input('Enter number: ')) 
# is_vip = True
# is_guest = False
# promo_code = input('Enter promo code or press Enter for empty: ').strip()

# final_price = cart_total

# if cart_total >= 50 or is_vip:
#     print("Free Shipping")
# else:
#     print("Paid shipping")

# if promo_code.upper() == "SAVE10" and not is_guest:
#     final_price = cart_total * 0.9
#     print(f"10% Discount. Final price: {final_price:.2f} ")
# else:
#     print(f"No discount. Final price: {final_price:.2f} ")

# if not (cart_total >= 50 or is_vip) and not (promo_code.upper == "SAVE10" and not is_guest):
#     print("You are entitled to nothing")


###########################
# Task 3
###########################

# correct_pin = 2026
# balance = 300.80

# enter_pin = int(input("Enter your PIN: "))

# if enter_pin == correct_pin:
#     request_amount = float(input("Please enter withdrawal amount: "))

#     if request_amount <= balance:
#         balance = balance - request_amount
#         print(f"Withdrawal successful! Remaining balance: ${balance:.2f}")
#     else:
#         print("Insufficient balance")

# else:
#     print("Incorrect PIN. Access Denied!")
