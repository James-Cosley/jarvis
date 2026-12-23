import random


class Village:

  def __init__(self, name):
    self.name = name
    self.year = 1
    self.seasons = ["Spring", "Summer", "Autumn", "Winter"]
    self.season_idx = 0

    # Resources
    self.wood = 20
    self.stone = 10
    self.food = 30
    self.gold = 50

    # Population & Buildings
    self.villagers = 2  # You and your spouse/partner
    self.houses = 1  # Each house holds 2 people
    self.farms = 0
    self.wood_sheds = 0

  @property
  def current_season(self):
    return self.seasons[self.season_idx]

  @property
  def max_population(self):
    return self.houses * 2

  def print_status(self):
    print("\n" + "=" * 45)
    print(
        f"🏰 {self.name} | Year {self.year} - {self.current_season.upper()}"
    )
    print("=" * 45)
    print(f"👥 Villagers: {self.villagers}/{self.max_population} capacity")
    print(
        f"🪵 Wood: {self.wood} | 🪨 Stone: {self.stone} | 🍖 Food: {self.food} |"
        f" 🪙 Gold: {self.gold}"
    )
    print(
        f"🏠 Houses: {self.houses} | 🌾 Farms: {self.farms} | 🪓 Wood Sheds:"
        f" {self.wood_sheds}"
    )
    print("-" * 45)

  def gather_resources(self):
    print("\nWhat would you like to focus on this season?")
    print("1. Chop Wood (+10 to 15 Wood)")
    print("2. Mine Stone (+6 to 10 Stone)")
    print("3. Hunt & Forage (+12 to 18 Food)")
    choice = input("Choose (1-3): ").strip()

    if choice == "1":
      amount = random.randint(10, 15)
      self.wood += amount
      print(f"🪓 You spent the season chopping timber and gained {amount} Wood.")
    elif choice == "2":
      amount = random.randint(6, 10)
      self.stone += amount
      print(f"⛏️ You gathered {amount} Stone from the nearby cliffs.")
    elif choice == "3":
      amount = random.randint(12, 18)
      self.food += amount
      print(f"🏹 A successful hunt! You stored {amount} Food.")
    else:
      print("You wasted time wandering the woods and gathered nothing.")

  def build_menu(self):
    print("\n--- 🔨 CONSTRUCTION MENU ---")
    print("1. Simple House (Cost: 15 Wood, 5 Stone) -> +2 Population Capacity")
    print(
        "2. Farm Field   (Cost: 10 Wood, 2 Stone) -> Produces Food in"
        " Spring/Summer/Autumn"
    )
    print(
        "3. Wood Shed    (Cost: 12 Wood, 4 Stone) -> Passively generates Wood"
        " each season"
    )
    print("4. Cancel")
    choice = input("Choose (1-4): ").strip()

    if choice == "1":
      if self.wood >= 15 and self.stone >= 5:
        self.wood -= 15
        self.stone -= 5
        self.houses += 1
        print("🏠 Built a Simple House! You can now recruit more villagers.")
      else:
        print("❌ Not enough resources!")
    elif choice == "2":
      if self.wood >= 10 and self.stone >= 2:
        self.wood -= 10
        self.stone -= 2
        self.farms += 1
        print("🌾 Built a Farm Field!")
      else:
        print("❌ Not enough resources!")
    elif choice == "3":
      if self.wood >= 12 and self.stone >= 4:
        self.wood -= 12
        self.stone -= 4
        self.wood_sheds += 1
        print("🪓 Built a Wood Shed!")
      else:
        print("❌ Not enough resources!")

  def recruit_villager(self):
    if self.villagers >= self.max_population:
      print(
          "\n❌ No empty beds! Build more houses before recruiting new"
          " villagers."
      )
      return

    if self.gold >= 20:
      self.gold -= 20
      self.villagers += 1
      print("\n🎉 A traveler joined your dynasty! (-20 Gold)")
    else:
      print("\n❌ You need 20 Gold to persuade a traveler to join your village.")

  def end_season(self):
    print(f"\n⏳ {self.current_season} comes to an end...")

    # Passive production
    wood_produced = self.wood_sheds * 6
    self.wood += wood_produced
    if wood_produced > 0:
      print(f"🪓 Your Wood Sheds produced +{wood_produced} Wood.")

    # Farming depends on season
    if self.farms > 0:
      if self.current_season == "Winter":
        print("❄️ Crops are frozen! Farms produced 0 Food this winter.")
      else:
        food_produced = self.farms * 10
        self.food += food_produced
        print(f"🌾 Your Farms harvested +{food_produced} Food.")

    # Taxes / Trade income from villagers
    gold_earned = self.villagers * 3
    self.gold += gold_earned
    print(f"🪙 Villagers sold crafts at the market for +{gold_earned} Gold.")

    # Consumption (Winter requires more food and firewood!)
    food_needed = self.villagers * (4 if self.current_season == "Winter" else 3)
    self.food -= food_needed
    print(f"🍖 Your villagers ate {food_needed} Food.")

    if self.current_season == "Winter":
      firewood_needed = self.houses * 5
      self.wood -= firewood_needed
      print(f"🔥 Burned {firewood_needed} Wood to survive the Winter freeze.")

    # Check survival conditions
    if self.food < 0 or self.wood < 0:
      print(
          "\n💀 STARVATION OR FREEZING! Your village could not survive the"
          " harsh conditions."
      )
      return False

    # Advance season/year
    self.season_idx += 1
    if self.season_idx >= len(self.seasons):
      self.season_idx = 0
      self.year += 1
      print(f"\n🎊 HAPPY NEW YEAR! Welcome to Year {self.year} of your dynasty.")

    return True


def main():
  print("Welcome to PYTHON DYNASTY!")
  village_name = (
      input("Name your new medieval settlement: ").strip() or "Oakvale"
  )
  village = Village(village_name)

  alive = True
  while alive:
    village.print_status()
    print("Actions for this season:")
    print("1. Gather Resources (Advances Season)")
    print("2. Build Structures")
    print("3. Recruit Villager (20 Gold)")
    print("4. Quit Game")

    action = input("\nSelect an action (1-4): ").strip()

    if action == "1":
      village.gather_resources()
      alive = village.end_season()
    elif action == "2":
      village.build_menu()
    elif action == "3":
      village.recruit_villager()
    elif action == "4":
      print("Saving dynasty... Goodbye!")
      break
    else:
      print("Invalid command.")

  print(f"\nGAME OVER. {village.name} survived until Year {village.year}.")


if __name__ == "__main__":
  main()