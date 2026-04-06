
def usd_to_inr(usd_amount):
    exchange_rate = 75.0  # Current exchange rate (subject to change)
    inr_amount = usd_amount * exchange_rate
    return inr_amount

usd_amount = float(input("Enter the amount in U.S. dollars: "))

inr_amount = usd_to_inr(usd_amount)

print("${} is equivalent to ₹{}".format(usd_amount, inr_amount))
