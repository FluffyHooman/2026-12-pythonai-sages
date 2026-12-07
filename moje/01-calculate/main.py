from datetime import datetime, timezone


def add_months(value: datetime, months: int) -> datetime:
    month_index = value.year * 12 + value.month - 1 + months
    year, month_zero_based = divmod(month_index, 12)
    month = month_zero_based + 1

    day = min(value.day, 28)
    while True:
        try:
            return value.replace(year=year, month=month, day=day)
        except ValueError:
            day -= 1


gagarin_launch = datetime(1961, 4, 12, 6, 7, tzinfo=timezone.utc)
armstrong_first_step = datetime(1969, 7, 21, 2, 56, 15, tzinfo=timezone.utc)

years = armstrong_first_step.year - gagarin_launch.year
if add_months(
    gagarin_launch.replace(year=gagarin_launch.year + years),
    0,
) > armstrong_first_step:
    years -= 1

calendar_start = gagarin_launch.replace(year=gagarin_launch.year + years)

months = 0
while True:
    next_month = add_months(calendar_start, months + 1)
    if next_month > armstrong_first_step:
        break
    months += 1

calendar_start = add_months(calendar_start, months)
remainder = armstrong_first_step - calendar_start

days = remainder.days
hours, remainder_seconds = divmod(remainder.seconds, 3600)
minutes, seconds = divmod(remainder_seconds, 60)

print(f"Years: {years}")
print(f"Months: {months}")
print(f"Days: {days}")
print(f"Hours: {hours}")
print(f"Minutes: {minutes}")
print(f"Seconds: {seconds}")