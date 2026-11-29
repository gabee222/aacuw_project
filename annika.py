import sqlite3
import matplotlib.pyplot as plt
from statistics import correlation
import numpy as np

rows = [ (2017, 161, 481, 289, 288, None),
        (2018, 174, 549, 288, 320, None),
        (2019, 174, 420, 320, 315, None),
        (2020, 163, 450, 315, 129, "COVID"),
        (2021, 67, 556, 129, 313, "COVID"),
        (2022, 104, 556, 313, 363, "MADE PLAYOFFS"),
        (2023, 135, 543, 363, 396, None),
        (2024, 173, 525, 396, 379, None),
        (2025, 185, 556, 379, 390, "MADE PLAYOFFS"),
        (2026, 202, 469, 390, None, None),
]

valid_rows = [r for r in rows if r[5] != "COVID"]

year = [r[0] for r in valid_rows]
playerExpenses = [r[1] for r in valid_rows]
playerExpensesNoNone = [r[1] for r in valid_rows if r[4] != None]
winPct = [r[2] for r in valid_rows]
winPctNoNone = [r[2] for r in valid_rows if r[4] != None]
revenue = [r[3] for r in valid_rows]
nextRevenue = [r[4] for r in valid_rows if r[4] != None]
notes = [r[5] for r in valid_rows]
regular = [r for r in valid_rows if r[5] != "MADE PLAYOFFS"]
playoff = [r for r in valid_rows if r[5] == "MADE PLAYOFFS"]
noNoneRegular = [r for r in valid_rows if r[5] != "MADE PLAYOFFS" and r[4] != None]
noNonePlayoff = [r for r in valid_rows if r[5] == "MADE PLAYOFFS" and r[4] != None]


# Expenses vs Wins
plt.figure()
plt.scatter([r[1] for r in regular], [r[2] for r in regular], color="steelblue", label="Did Not Make Playoffs")
plt.scatter([r[1] for r in playoff], [r[2] for r in playoff], color="goldenrod", label="Made Playoffs")
plt.xlabel("Player Expenses ($M)")
plt.ylabel("Wins / 1000 Games")
plt.title("Player Expenses Relation to Win Percentage")
r_val = correlation(playerExpenses, winPct)
slope, intercept = np.polyfit(playerExpenses, winPct, 1)
plt.plot(
    [r[1] for r in valid_rows],
    slope * np.array(playerExpenses) + intercept,
    "--",
    color="gray",
    label=f"Trendline (r = {r_val:.2f})"
)
plt.legend()
plt.savefig("expenses_v_wins.png")


# Wins vs Following Revenue
plt.figure()
plt.scatter([r[2] for r in noNoneRegular], [r[4] for r in noNoneRegular], color="steelblue", label="Did Not Make Playoffs")
plt.scatter([r[2] for r in noNonePlayoff], [r[4] for r in noNonePlayoff], color="goldenrod", label="Made Playoffs")
plt.xlabel("Wins / 1000 Games in Season n")
plt.ylabel("Revenue of Season n+1 ($M)")
plt.title("Win Percentage Relation to Following Season's Revenue")
r_val = correlation(winPctNoNone, nextRevenue)
slope, intercept = np.polyfit(winPctNoNone, nextRevenue, 1)
plt.plot(
    [r[2] for r in valid_rows if r[4] != None],
    slope * np.array(winPctNoNone) + intercept,
    "--",
    color="gray",
    label=f"Trendline (r = {r_val:.2f})"
)
plt.legend()
plt.savefig("wins_v_next_rev.png")


# Expenses vs Following Revenue
plt.figure()
plt.scatter([r[1] for r in noNoneRegular], [r[4] for r in noNoneRegular], color="steelblue", label="Did Not Make Playoffs")
plt.scatter([r[1] for r in noNonePlayoff], [r[4] for r in noNonePlayoff], color="goldenrod", label="Made Playoffs")
plt.xlabel("Player Expenses in Season n ($M)")
plt.ylabel("Revenue of Season n+1 ($M)")
plt.title("Player Expenses Relation to Following Season's Revenue")
r_val = correlation(playerExpensesNoNone, nextRevenue)
slope, intercept = np.polyfit(playerExpensesNoNone, nextRevenue, 1)
plt.plot(
    [r[1] for r in valid_rows if r[4] != None],
    slope * np.array(playerExpensesNoNone) + intercept,
    "--",
    color="gray",
    label=f"Trendline (r = {r_val:.2f})"
)
plt.legend()
plt.savefig("expenses_v_next_rev.png")