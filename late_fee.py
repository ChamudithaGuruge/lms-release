# late_fee.py
import config
 
def calculate_late_fee(days_late):
    fee = days_late * config.RATE_PER_DAY
    print(f"Calculated late fee for {days_late} days late: {fee}")
    return min(fee, config.MAX_FEE)

calculate_late_fee(5)

print("Done")
