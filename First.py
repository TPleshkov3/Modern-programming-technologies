from datetime import datetime
now = datetime.now()
current_year = now.year
next_year = current_year + 1
new_year = datetime(next_year, 1, 1)
ask = new_year - now
days = ask.days
seconds = ask.seconds
hours = seconds // 3600
print(f"До Нового года осталось: {days} дней и {hours} часов.")