import random
import time
import sys
import os

# ==============================
# Player Class
# Handles player stats, combat actions, inventory, and progression
# ==============================
class Player:
    def __init__(self, name, player_class):
        self.name = name
        self.player_class = player_class
        self.level = 1
        self.exp = 0
        self.exp_to_next = 100
        
        # ---- Base Stats ----
        # Runners are fast and agile; Walkers are slower but tougher
        if player_class == "Runner":
            self.max_health = 80
            self.health = 80
            self.strength = 8
            self.agility = 15
            self.magic = 7
            self.dodge_chance = 0.3
            self.damage_resistance = 0.1
            self.speed = 2
        else:  # Walker class
            self.max_health = 120
            self.health = 120
            self.strength = 12
            self.agility = 7
            self.magic = 11
            self.dodge_chance = 0.1
            self.damage_resistance = 0.3
            self.speed = 1
            
        # Player state variables
        self.inventory = []
        self.current_weapon = None
        self.current_armor = None
        self.location = "The Blood Halls"
        
    # ---- Combat: Player Attack ----
    def attack(self):
        base_damage = self.strength // 2
        if self.current_weapon:
            base_damage += self.current_weapon.damage_boost
            
        # Chance for a critical hit based on agility
        crit_chance = self.agility / 100
        if random.random() < crit_chance:
            base_damage *= 2
            print(f"\033[91mCRITICAL HIT!\033[0m")
            
        # Add small random variation to damage
        damage = max(1, base_damage + random.randint(-2, 3))
        return damage
    
    # ---- Combat: Taking Damage ----
    def take_damage(self, damage):
        # Apply damage resistance and check for dodge
        actual_damage = max(1, int(damage * (1 - self.damage_resistance)))
        if random.random() < self.dodge_chance:
            print(f"\033[92m{self.name} dodged the attack!\033[0m")
            return 0
            
        self.health -= actual_damage
        return actual_damage
    
    # ---- Healing ----
    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
        
    # ---- Inventory Management ----
    def add_item(self, item):
        self.inventory.append(item)
        
    def use_item(self, item_index):
        # Use an item from inventory (heal, equip weapon, use artifact, etc.)
        if 0 <= item_index < len(self.inventory):
            item = self.inventory[item_index]
            if item.use(self):
                self.inventory.pop(item_index)
                return True
        return False
        
    # ---- Level Progression ----
    def level_up(self):
        # Increase stats and restore full health
        self.level += 1
        self.max_health += 10
        self.health = self.max_health
        self.strength += 2
        self.agility += 2
        self.magic += 2
        
        print(f"\033[94mLevel up! {self.name} is now level {self.level}!\033[0m")
        print(f"Health: {self.max_health}, Strength: {self.strength}, Agility: {self.agility}, Magic: {self.magic}")
        
    def gain_exp(self, amount):
        # Gain experience and trigger level up if threshold met
        self.exp += amount
        if self.exp >= self.exp_to_next:
            self.exp -= self.exp_to_next
            self.exp_to_next = int(self.exp_to_next * 1.5)
            self.level_up()
            
    # ---- Helper Methods ----
    def is_alive(self):
        return self.health > 0
        
    def display_status(self):
        # Health bar visualization
        health_bar = "█" * (self.health // 5) + "░" * ((self.max_health - self.health) // 5)
        print(f"\n{self.name} - Level {self.level} {self.player_class}")
        print(f"Health: [{health_bar}] {self.health}/{self.max_health}")
        print(f"Strength: {self.strength}, Agility: {self.agility}, Magic: {self.magic}")
        print(f"Location: {self.location}")
        
    def display_inventory(self):
        if not self.inventory:
            print("Inventory is empty.")
            return
        print("\nInventory:")
        for i, item in enumerate(self.inventory):
            print(f"{i+1}. {item.name} - {item.description}")


# ==============================
# Enemy Class
# Handles enemy stats, attacks, and special abilities
# ==============================
class Enemy:
    def __init__(self, name, health, damage, enemy_type, level):
        self.name = name
        self.max_health = health
        self.health = health
        self.damage = damage
        self.enemy_type = enemy_type
        self.level = level
        self.abilities = []
        
        # Assign unique abilities per enemy type
        if enemy_type == "Imp":
            self.abilities.append("Hellfire Swipe")
        elif enemy_type == "Lost Soul":
            self.abilities.append("Soul Drain")
        elif enemy_type == "Hell Knight":
            self.abilities.append("Demonic Slam")
        elif enemy_type == "Cacodemon":
            self.abilities.append("Blood Ball")
        elif enemy_type == "Arch-Vile":
            self.abilities.append("Infernal Resurrection")
            
    def attack(self):
        # Random chance to use a special ability
        if self.abilities and random.random() < 0.3:
            ability = random.choice(self.abilities)
            if ability == "Hellfire Swipe":
                print(f"\033[91m{self.name} uses Hellfire Swipe!\033[0m")
                return self.damage + 3
            elif ability == "Soul Drain":
                print(f"\033[91m{self.name} uses Soul Drain!\033[0m")
                return self.damage + 2
            elif ability == "Demonic Slam":
                print(f"\033[91m{self.name} uses Demonic Slam!\033[0m")
                return self.damage + 5
            elif ability == "Blood Ball":
                print(f"\033[91m{self.name} uses Blood Ball!\033[0m")
                return self.damage + 4
            elif ability == "Infernal Resurrection":
                print(f"\033[91m{self.name} uses Infernal Resurrection!\033[0m")
                self.health += 10
                return self.damage
                
        # Default basic attack with small random variation
        return self.damage + random.randint(-1, 2)
        
    def take_damage(self, damage):
        self.health -= damage
        return damage
        
    def is_alive(self):
        return self.health > 0
        
    def display_status(self):
        health_bar = "█" * (self.health // 5) + "░" * ((self.max_health - self.health) // 5)
        print(f"\n{self.name} (Level {self.level})")
        print(f"Health: [{health_bar}] {self.health}/{self.max_health}")


# ==============================
# Item Class
# Represents potions, weapons, and artifacts
# ==============================
class Item:
    def __init__(self, name, description, item_type, effect_value=0):
        self.name = name
        self.description = description
        self.item_type = item_type  # e.g., "potion", "weapon", "artifact"
        self.effect_value = effect_value
        
        # Set specific effects
        if "Soul Tonic" in name:
            self.heal_amount = 30
        elif "Infernal Blade" in name:
            self.damage_boost = 5
        elif "Warded Amulet" in name:
            self.magic_resistance = 0.3
            
    # Apply item effects to player
    def use(self, player):
        if self.item_type == "potion":
            if "Soul Tonic" in self.name:
                player.heal(self.heal_amount)
                print(f"\033[92mUsed {self.name}. Restored {self.heal_amount} HP.\033[0m")
                return True
                
        elif self.item_type == "weapon":
            player.current_weapon = self
            print(f"\033[92mEquipped {self.name}. Damage boosted.\033[0m")
            return False  # Weapon stays equipped
            
        elif self.item_type == "artifact":
            if "Warded Amulet" in self.name:
                player.damage_resistance += self.magic_resistance
                print(f"\033[92mUsed {self.name}. Magic resistance increased.\033[0m")
                return True
                
        return False


# ==============================
# Combat System
# Manages turn-based combat flow
# ==============================
class CombatSystem:
    @staticmethod
    def start_combat(player, enemy):
        print(f"\n\033[91mA {enemy.name} appears!\033[0m")
        
        # Determine who attacks first
        player_initiative = player.agility + random.randint(1, 10)
        enemy_initiative = enemy.level * 2 + random.randint(1, 10)
        player_turn = player_initiative > enemy_initiative
        
        # Turn loop
        while player.is_alive() and enemy.is_alive():
            if player_turn:
                CombatSystem.player_turn(player, enemy)
            else:
                CombatSystem.enemy_turn(player, enemy)
            player_turn = not player_turn
            
        # Combat results
        if player.is_alive():
            exp_gained = enemy.level * 10
            print(f"\033[92mYou defeated the {enemy.name} and gained {exp_gained} experience!\033[0m")
            player.gain_exp(exp_gained)
            
            # Chance to find a random item
            if random.random() < 0.4:
                item = CombatSystem.generate_random_item(player.level)
                player.add_item(item)
                print(f"\033[92mYou found a {item.name}!\033[0m")
                
            return True
        else:
            return False
            
    @staticmethod
    def player_turn(player, enemy):
        print("\n" + "="*50)
        player.display_status()
        enemy.display_status()
        print("="*50)
        
        while True:
            print("\nChoose your action:")
            print("1. Attack")
            print("2. Defend (reduces next damage by 50%)")
            print("3. Use Item")
            print("4. Run")
            
            try:
                choice = int(input("Enter your choice (1-4): "))
                
                # Attack
                if choice == 1:
                    damage = player.attack()
                    enemy.take_damage(damage)
                    print(f"\033[93mYou attack the {enemy.name} for {damage} damage!\033[0m")
                    break
                    
                # Defend
                elif choice == 2:
                    print("\033[93mYou brace for the next attack.\033[0m")
                    player.defending = True
                    break
                    
                # Use Item
                elif choice == 3:
                    if not player.inventory:
                        print("You have no items to use!")
                        continue
                        
                    player.display_inventory()
                    try:
                        item_choice = int(input("Select item to use (0 to cancel): ")) - 1
                        if item_choice == -1:
                            continue
                        if player.use_item(item_choice):
                            break
                        else:
                            print("Item equipped.")
                            break
                    except (ValueError, IndexError):
                        print("Invalid item selection.")
                        
                # Attempt to Run
                elif choice == 4:
                    escape_chance = player.agility / 100
                    if random.random() < escape_chance:
                        print("\033[92mYou successfully escaped from combat!\033[0m")
                        return True
                    else:
                        print("\033[91mYou failed to escape!\033[0m")
                        break
                else:
                    print("Invalid choice. Please enter 1-4.")
                    
            except ValueError:
                print("Invalid input. Please enter a number.")
                
        return False
        
    @staticmethod
    def enemy_turn(player, enemy):
        # Handle defend state (reduces damage)
        if hasattr(player, 'defending') and player.defending:
            damage = max(1, enemy.attack() // 2)
            player.defending = False
        else:
            damage = enemy.attack()
            
        # Apply damage to player
        actual_damage = player.take_damage(damage)
        if actual_damage > 0:
            print(f"\033[91mThe {enemy.name} attacks you for {actual_damage} damage!\033[0m")
            
    # ---- Generate Random Loot ----
    @staticmethod
    def generate_random_item(level):
        items = [
            Item("Soul Tonic", "Restores 30 HP", "potion"),
            Item("Lesser Soul Tonic", "Restores 15 HP", "potion"),
            Item("Infernal Blade", "Increases attack damage", "weapon", 5),
            Item("Hellforged Sword", "Greatly increases attack damage", "weapon", 8),
            Item("Warded Amulet", "Reduces magic damage", "artifact", 0.3),
            Item("Demonic Shield", "Reduces all damage", "artifact", 0.2)
        ]
        
        # Add high-tier items for advanced players
        if level > 2:
            items.extend([
                Item("Greater Soul Tonic", "Restores 50 HP", "potion"),
                Item("Soul Reaver", "Massively increases attack damage", "weapon", 12)
            ])
        return random.choice(items)


# ==============================
# DungeonLevel Class
# Represents a stage of the dungeon with encounters and narrative
# ==============================
class DungeonLevel:
    def __init__(self, name, description, enemies, level_num):
        self.name = name
        self.description = description
        self.enemies = enemies
        self.level_num = level_num
        self.completed = False
        
    def enter_level(self, player):
        player.location = self.name
        print(f"\n\033[95m{self.name}\033[0m")
        print(self.description)
        input("Press Enter to continue...")
        
        # Number of encounters per level (2–4)
        encounters = random.randint(2, 4)
        for i in range(encounters):
            if not self.generate_encounter(player):
                return False  # Player died
                
            # Short rest between encounters
            if i < encounters - 1:
                print("\nYou catch your breath and continue deeper into the dungeon...")
                time.sleep(1)
                
        self.completed = True
        return True
        
    def generate_encounter(self, player):
        # Enemy difficulty scales with level
        enemy_level = max(1, player.level - 1 + self.level_num)
        
        # Choose enemy type based on dungeon depth
        if self.level_num == 1:
            enemy_type = random.choice(["Imp", "Lost Soul"])
        elif self.level_num == 2:
            enemy_type = random.choice(["Imp", "Lost Soul", "Hell Knight"])
        else:
            enemy_type = random.choice(["Hell Knight", "Cacodemon", "Arch-Vile"])
            
        # Create enemy stats based on type
        if enemy_type == "Imp":
            health = 30 + (enemy_level * 5)
            damage = 5 + enemy_level
            enemy = Enemy("Imp", health, damage, "Imp", enemy_level)
        elif enemy_type == "Lost Soul":
            health = 25 + (enemy_level * 4)
            damage = 7 + enemy_level
            enemy = Enemy("Lost Soul", health, damage, "Lost Soul", enemy_level)
        elif enemy_type == "Hell Knight":
            health = 50 + (enemy_level * 8)
            damage = 10 + enemy_level
            enemy = Enemy("Hell Knight", health, damage, "Hell Knight", enemy_level)
        elif enemy_type == "Cacodemon":
            health = 40 + (enemy_level * 7)
            damage = 12 + enemy_level
            enemy = Enemy("Cacodemon", health, damage, "Cacodemon", enemy_level)
        elif enemy_type == "Arch-Vile":
            health = 60 + (enemy_level * 10)
            damage = 15 + enemy_level
            enemy = Enemy("Arch-Vile", health, damage, "Arch-Vile", enemy_level)
            
        return CombatSystem.start_combat(player, enemy)


# ==============================
# Game Class
# Controls the full game flow, story progression, and endings
# ==============================
class Game:
    def __init__(self):
        self.player = None
        self.levels = []
        self.choices = []
        self.initialize_levels()
        
    def initialize_levels(self):
        # Create dungeon stages
        level1 = DungeonLevel(
            "The Blood Halls", 
            "You awaken in a corridor of pulsating flesh and bone...",
            ["Imp", "Lost Soul"], 
            1
        )
        level2 = DungeonLevel(
            "The Abyss Gate",
            "A massive obsidian gate carved with demonic script...",
            ["Imp", "Lost Soul", "Hell Knight", "Cacodemon"],
            2
        )
        level3 = DungeonLevel(
            "The Final Rift",
            "Before you floats a tear in reality itself, swirling with crimson energy.",
            ["Hell Knight", "Cacodemon", "Arch-Vile"],
            3
        )
        self.levels = [level1, level2, level3]
        
    # ---- Game Start ----
    def start_game(self):
        self.show_title()
        self.create_character()
        
        # Intro story
        print("\n\033[95mHELL'S RUN\033[0m")
        print("You were part of an expedition to explore a dimensional rift...")
        input("\nPress Enter to continue...")
        
        # Progress through dungeon levels
        for i, level in enumerate(self.levels):
            if not level.enter_level(self.player):
                print("\n\033[91mYou have been consumed by the abyss...\033[0m")
                self.game_over("consumed")
                return
                
            if i < len(self.levels) - 1:
                self.show_interlude(i)
                if i == 0:
                    self.blood_halls_choice()
                elif i == 1:
                    self.abyss_gate_choice()
        
