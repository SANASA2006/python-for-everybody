hrs = float(input("Enter Hour: "))
rate = float(input("Enter Rate: "))

if hrs <= 40:
    pay = hrs * rate
else:
    pay = 40 * hrs + (hrs - 40) * 1.5 * rate

print("Pay:" , pay)
