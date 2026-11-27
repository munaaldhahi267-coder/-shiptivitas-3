import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

con = sqlite3.connect("shiptivity.db")

dau = pd.read_sql_query("SELECT date(login_timestamp,'unixepoch') AS day, COUNT(DISTINCT user_id) AS n FROM login_history GROUP BY day ORDER BY day", con, parse_dates=["day"])
cards = pd.read_sql_query("SELECT cardID, COUNT(*) AS n FROM card_change_history WHERE oldStatus IS NOT NULL AND newStatus != oldStatus GROUP BY cardID ORDER BY n DESC", con)

release = pd.Timestamp("2018-06-02")
before = dau[dau["day"] < release]["n"].mean()
after = dau[dau["day"] >= release]["n"].mean()

plt.figure(figsize=(12, 5))
plt.plot(dau["day"], dau["n"])
plt.axvline(release, color="red", linestyle="--", label="Kanban release")
plt.axhline(before, color="gray", linestyle=":", label=f"Avg before: {before:.2f}")
plt.axhline(after, color="green", linestyle=":", label=f"Avg after: {after:.2f}")
plt.title("Daily Active Users Before and After Kanban Release")
plt.xlabel("Date")
plt.ylabel("Daily active users")
plt.legend()
plt.tight_layout()
plt.savefig("dau_before_after.png", dpi=150)

plt.figure(figsize=(14, 5))
plt.bar(cards["cardID"].astype(str), cards["n"])
plt.title("Status Changes by Card")
plt.xlabel("Card ID")
plt.ylabel("Status changes")
plt.xticks(rotation=90, fontsize=6)
plt.tight_layout()
plt.savefig("status_changes_by_card.png", dpi=150)