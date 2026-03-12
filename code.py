#1


# 1. How many seconds are there in 42 minutes 42 seconds?
minutes = 42
seconds = 42
total_seconds = minutes * 60 + seconds
print("1. Total seconds:", total_seconds)

# 2. How many miles are there in 10 kilometers?
km = 10
km_per_mile = 1.61
miles = km / km_per_mile
print("2. Miles in 10 km:", miles)

# 3. Average pace and speed
total_time_seconds = 42 * 60 + 42
total_time_hours = total_time_seconds / 3600

distance_miles = 10 / 1.61

# pace (seconds per mile)
pace_seconds_per_mile = total_time_seconds / distance_miles
pace_minutes = int(pace_seconds_per_mile // 60)
pace_seconds = int(pace_seconds_per_mile % 60)

# speed (miles per hour)
speed_mph = distance_miles / total_time_hours

print("3. Average pace:", pace_minutes, "minutes", pace_seconds, "seconds per mile")
print("   Average speed:", speed_mph, "miles per hour")






#2
import time

# current time in seconds since epoch
current_time = time.time()

# seconds in a day
seconds_per_day = 24 * 60 * 60

# number of days since epoch
days = int(current_time // seconds_per_day)

# remaining seconds in the current day
remaining_seconds = current_time % seconds_per_day

# convert to hours, minutes, seconds
hours = int(remaining_seconds // 3600)
remaining_seconds %= 3600

minutes = int(remaining_seconds // 60)
seconds = int(remaining_seconds % 60)

print("Days since epoch:", days)
print("Current time:", hours, "hours", minutes, "minutes", seconds, "seconds")





#3
import math

# 1. Volume of a sphere with radius = 5
r = 5
volume = (4/3) * math.pi * r**3
print("1. Volume of sphere:", volume)

# 2. Total wholesale cost for 60 books
cover_price = 24.95
discount = 0.40
price_after_discount = cover_price * (1 - discount)

copies = 60
book_cost = price_after_discount * copies

shipping = 3 + (copies - 1) * 0.75

total_cost = book_cost + shipping
print("2. Total wholesale cost:", total_cost)

# 3. Time you get home
start_hour = 6
start_min = 52

easy_pace = 8*60 + 15
tempo_pace = 7*60 + 12

total_run_time = easy_pace + 3*tempo_pace + easy_pace

start_seconds = start_hour*3600 + start_min*60
finish_seconds = start_seconds + total_run_time

hour = finish_seconds // 3600
minute = (finish_seconds % 3600) // 60
second = finish_seconds % 60

print("3. Time you get home:", int(hour), ":", int(minute), ":", int(second))








#4.1
def do_twice(f):
    f()
    f()

def do_four_times(f):
    do_twice(f)
    do_twice(f)

def print_beam():
    print('+ - - - -', end=' ')

def print_post():
    print('|        ', end=' ')

def print_beams():
    do_twice(print_beam)
    print('+')

def print_posts():
    do_twice(print_post)
    print('|')

def print_row():
    print_beams()
    do_four_times(print_posts)

def draw_grid():
    do_twice(print_row)
    print_beams()

# Gọi hàm để vẽ lưới 2x2
draw_grid()








#4.2
def print_beams_4():
    do_four_times(print_beam)
    print('+')

def print_posts_4():
    do_four_times(print_post)
    print('|')

def print_row_4():
    print_beams_4()
    do_four_times(print_posts_4)

def draw_grid_4():
    do_four_times(print_row_4)
    print_beams_4()

print("\nLưới 4x4:")
draw_grid_4()
