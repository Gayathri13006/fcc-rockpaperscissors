# main.py

from RPS_game import play, quincy, mrugesh, abbey, kris
from RPS import player

print("\nTesting your bot vs all FCC bots (1000 rounds each):\n")

print("vs Quincy: ", play(player, quincy, 1000))
print("vs Mrugesh:", play(player, mrugesh, 1000))
print("vs Abbey:  ", play(player, abbey, 1000))
print("vs Kris:   ", play(player, kris, 1000))

# Uncomment to run FCC unit tests:
# import test_module
