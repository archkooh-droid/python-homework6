from calendar import month
months_user = ("January", "February", "March",
         "April", "May", "June", "July", "August",
         "September", "October", "November","December")
month_number = int(input("Enter the month  number of seasons(1-12): "))
if 1 <= month_number <= 12:
    months = months_user[month_number-1]
print(f"the month number {month_number} is (months).")
seasons = ["spring","summer","autumn"," winter"]
if month_number in (12, 1, 2):
    season = seasons[3]
elif month_number in (3, 4, 5):
  season = seasons[0]
elif month_number in (6, 7, 8):
 season = seasons[1]
else:
     season = seasons[2]
print(f"The season is {season}.")




