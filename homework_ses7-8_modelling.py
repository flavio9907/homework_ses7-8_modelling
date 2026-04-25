import numpy as np
import matplotlib.pyplot as plt

players = [
    "Retegui", "Kean", "Lookman", "Thuram",
    "Lukaku", "Pulisic", "Lautaro", "Lucca",
    "Orsolini", "Dovbyk"
]

goals =   [25, 19, 15, 14, 14, 13, 12, 11, 10, 10]
assists = [ 5,  4,  6,  3, 10,  8,  5,  3,  5,  4]

contributions = np.array(goals) + np.array(assists)

sorted_indices = np.argsort(contributions)[::-1]
players = [players[i] for i in sorted_indices]
contributions = contributions[sorted_indices]

fig, ax = plt.subplots(figsize=(14, 7))
ax.bar(players, contributions)

ax.set_title("Serie A Top 10 Goal Contributors 2024/25 (Goals + Assists)")
ax.set_xlabel("Player")
ax.set_ylabel("Goal Contributions")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()