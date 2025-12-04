import random

# --- Person factory with job-based stats ---
def Person_new(name, age, eyes, job):
    # Define job-based stats and dialogue
    job_data = {
        "boxer": {"hp": 150, "damage": (15, 35), "dialogue": "You want a piece of me?"},
        "baby": {"hp": 50, "damage": (1, 5), "dialogue": "Goo goo ga ga!"},
        "wizard": {"hp": 100, "damage": (10, 30), "dialogue": "Behold my mystical power!"},
        "chef": {"hp": 120, "damage": (8, 20), "dialogue": "Dinner’s served… and it’s you!"},
        "teacher": {"hp": 110, "damage": (5, 15), "dialogue": "Class is in session!"},
    }

    # Default fallback job
    stats = job_data.get(job.lower(), {"hp": 100, "damage": (5, 15), "dialogue": "Let's do this!"})

    # Create the person dictionary
    person = {
        "name": name,
        "age": age,
        "eyes": eyes,
        "job": job,
        "hp": stats["hp"],
        "damage": stats["damage"],
        "dialogue": stats["dialogue"],
    }

    # Methods
    def talk(words=None):
        if not words:
            words = person["dialogue"]
        print(f"{person['name']} the {person['job']}: \"{words}\" (HP: {person['hp']})")

    def hit(target):
        if person["hp"] <= 0:
            print(f"{person['name']} can't attack — they're already down!")
            return
        if target["hp"] <= 0:
            print(f"{target['name']} is already knocked out!")
            return

        damage = random.randint(*person["damage"])
        target["hp"] -= damage
        print(f"{person['name']} the {person['job']} hits {target['name']} for {damage} damage!")

        if target["hp"] <= 0:
            target["hp"] = 0
            print(f"--> {target['name']} has been knocked out!")
        else:
            print(f"--> {target['name']} now has {target['hp']} HP left.")

    # Attach methods
    person["talk"] = talk
    person["hit"] = hit

    return person

# --- Fight club simulation ---
def simulate_fight_club(people, max_rounds=100, seed=None):
	"""
	people: list of person dicts (from Person_new)
	max_rounds: safety limit
	seed: optional random seed for reproducible runs
	"""
	if seed is not None:
		random.seed(seed)
		
	round_no = 0
	print("=== Fight Club Begins! ===")
	print("Participants:")
	for p in people:
		print(f" - {p['name']} the {p['job']} (HP: {p['hp']}, Damage: {p['damage']})")
	print()
	
	while round_no < max_rounds:
		round_no += 1
		alive = [p for p in people if p["hp"] > 0]
		if len(alive) <= 1:
			break
			
		print(f"\n--- Round {round_no} (alive: {len(alive)}) ---")
		
		# Snapshot of turn order: each alive person at start of round gets a turn
		turn_order = list(alive)
		for attacker in turn_order:
			# attacker might have been knocked out earlier this round
			if attacker["hp"] <= 0:
				continue
			
			targets = [p for p in people if p["hp"] > 0 and p is not attacker]
			if not targets:
				# no one else alive
				break
				
			target = random.choice(targets)
			attacker["hit"](target)
			
			# short-circuit if fight finished
			alive_now = [p for p in people if p["hp"] > 0]
			if len(alive_now) <= 1:
				break
				
			
		# Optional: show a short status after round
		status = ", ".join(f"{p['name']}({p['hp']})" for p in people)
		print(f"End of round {round_no} status: {status}")
		
	# Fight finished or reached max rounds
	survivors = [p for p in people if p["hp"] > 0]
	print("\n=== Fight Club Over ===")
	if len(survivors) == 1:
		winner = survivors[0]
		print(f"Winner: {winner['name']} the {winner['job']} with {winner['hp']} HP left!")
	elif len(survivors) > 1:
		names = ", ".join(f"{s['name']}({s['hp']})" for s in survivors)
		print(f"Tie / survivors after {round_no} rounds: {names}")
	else:
		print("Everyone was knocked out! No winners.")
		
# --- Example usage ---
if __name__ == "__main__":
	# create fighters
	becky = Person_new("Becky", 39, "green", "boxer")
	alex = Person_new("Alex", 28, "blue", "baby")
	chris = Person_new("Chris", 35, "brown", "wizard")
	sam = Person_new("Sam", 40, "hazel", "chef")
	pat = Person_new("Pat", 45, "gray", "teacher")
	
	fighters = [becky, alex, chris, sam, pat]
	
	# Optional: they say their catchphrases before the fight
	for f in fighters:
		f["talk"]()
		
	# Run the fight club (seed=42 for reproducible example runs)
	simulate_fight_club(fighters, max_rounds=50, seed=42)
