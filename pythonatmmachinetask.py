# # Initial Data
# pin = 1234
# balance = 10000

# # PIN Login
# entered_pin = int(input("Enter your PIN: "))   # (user se pin liya)
# if entered_pin != pin:            #(agar pin galt huaa to incorrect pin print karega)
#     print("incorrect pin")
# else:
#     while True:
#       print("--- welcome to python atm ---")
#       print("1.check balance")
#       print("2.deposit money")
#       print("3.withdrawl money")
#       print("4.exit")
#                                      #(pin sahi huaa to ye sab print karega)
#       choice =input("enter your choice:")         #(humko jo bhi detailes dekhna hai hum choice se dekh sakte hai)
#       if choice == "1":
#             print("Your balance is:", balance)

#       elif choice == "2":
#         amount = float(input("Enter amount to deposit: "))
#         if amount > 0:
#             balance = balance + amount
#             print("Deposited! New balance:", balance)
#         else:
#             print("Amount must be greater than 0.")

#       elif choice == "3":
#         amount = float(input("Enter amount to withdraw: "))
#         if amount <= 0:
#             print("Amount must be greater than 0.")
#         elif amount > balance:
#             print("Insufficient balance!")
#         else:
#             balance = balance - amount
#             print("Withdrawn! New balance:", balance)

#       elif choice == "4":
#         print("Thank you!")
#         break