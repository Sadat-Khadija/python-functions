# This function computes the total number of days based on the
# number of years, months, and days provided by the user.

def find_total_days(years, months, days):
    # Convert years into days (years * 360),
    # convert months into days (months * 28),
    # then add the remaining days.
    total_days = (years * 360) + (months * 28) + days
    return total_days

# Example function call
print(find_total_days(2, 5, 23))
