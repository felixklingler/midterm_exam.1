def days_since_birthday(birthday):
    # Step 1: Extract birth year
    parts = birthday.split("-")
    birth_year = int(parts[2])

    # Step 2: Define current year manually
    current_year = 2026

    total_days = 0

    # Step 3: Loop through full years in between
    for year in range(birth_year + 1, current_year):

        # Step 4: Check if leap year
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days

print(days_since_birthday("06-02-2005"))
