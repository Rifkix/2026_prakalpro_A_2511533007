schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}


Busiest_day = ""
most = 0
for day, courses in schedule.items():
    if len(courses) > most:
        Busiest_day = day
        most = len(courses)
print("Busiest day: " + Busiest_day + " (" + str(most) + " courses)")


course = input("Course name: ")
count = 0
for day, courses in schedule.items():
    if course in courses:
        count = count + 1
print(course + ":", count, "days")