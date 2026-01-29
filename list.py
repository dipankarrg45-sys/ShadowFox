# Initial Justice League list
justice_league = ["Superman", "Batman", "Wonder Woman",
                  "Flash", "Aquaman", "Green Lantern"]

print("Initial Justice League:", justice_league)

# 1. Number of members
print("Number of members:", len(justice_league))

# 2. Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("After adding Batgirl and Nightwing:", justice_league)

# 3. Move Wonder Woman to the beginning (leader)
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("After making Wonder Woman the leader:", justice_league)

# 4. Separate Aquaman and Flash
# Choosing 'Green Lantern' to move between them
justice_league.remove("Green Lantern")

aquaman_index = justice_league.index("Aquaman")
justice_league.insert(aquaman_index + 1, "Green Lantern")

print("After separating Aquaman and Flash:", justice_league)

# 5. Replace the list with a new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl",
                  "Martian Manhunter", "Green Arrow"]
print("New Justice League team:", justice_league)

# 6. Sort alphabetically and find the new leader
justice_league.sort()
print("Sorted Justice League:", justice_league)
print("New Leader:", justice_league[0])
