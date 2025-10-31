import math
import tkinter as tk

baseTime = float(input("Base lap time on fresh tyres "))
laps = int(input("Number of laps "))
degRate = float(input("Degradation rate (seconds lost per lap) "))

last_lap_time = baseTime + ((laps - 1) * degRate)

degFactor = (laps * (laps - 1)) / 2
total_time_lost = degRate * degFactor

print(f'You drove for {laps} laps. Your tyre degradation rate was {degRate:.3f} seconds/lap.')
print(f'The time of your first lap was {baseTime:.3f} seconds.')
print(f'The time of your last lap (lap {laps}) was {last_lap_time:.3f} seconds.')
print(f'The total amount of time that you lost to degradation was {round(total_time_lost, 3)} seconds.')