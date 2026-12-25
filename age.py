from datetime import date
import calendar

def add_months(d, months):
    """Add months to a date, using the month's last day if needed."""
    year, month = divmod(d.year * 12 + d.month - 1 + months, 12)
    month += 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)

def calculate_age(birthday, today):
    total_months = (today.year - birthday.year) * 12 + today.month - birthday.month
    if add_months(birthday, total_months) > today:
        total_months -= 1

    years, months = divmod(total_months, 12)
    days = (today - add_months(birthday, total_months)).days
    return years, months, days

birthday = date(1998, 8, 3)
years, months, days = calculate_age(birthday, date.today())

print(f"My Age: {years} years, {months} months, {days} days")