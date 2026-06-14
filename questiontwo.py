import random

random.seed(42)

friends = ["Ramesh", "Sunita", "Bikash", "Anjali", "Dipak"]
total_bill = 3750

def split_bill(friends, total):
    return total / len(friends)

def pick_lucky(friends):
    return random.choice(friends)

def final_summary(friends, total):
    share = split_bill(friends, total)
    lucky = pick_lucky(friends)         # local variable

    print(f"Total Bill  : NPR {total}")
    print(f"Each person pays: NPR {share:.2f}")
    print()

    for person in friends:
        if person == lucky:
            lucky_total = share + 50    # local variable
            print(f"  {person}: NPR {share:.2f} + NPR 50 lucky tax = NPR {lucky_total:.2f} ⭐")
        else:
            print(f"  {person}: NPR {share:.2f}")

    print(f"\n Lucky person: {lucky} pays an extra NPR 50!")

final_summary(friends, total_bill)