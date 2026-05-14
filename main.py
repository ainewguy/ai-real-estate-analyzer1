lead = {
    "years_owned": 20,
    "moving_sale": True,
    "absentee_owner": False
}

score = 0

if lead["years_owned"] > 15:
    score += 20

if lead["moving_sale"]:
    score += 40

print("Lead Score:", score)
