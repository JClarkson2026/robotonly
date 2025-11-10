# 🩸 Hell’s Run
*A terminal-based, Doom-inspired dungeon escape RPG.*

---

## 📖 Game Concept

**Hell’s Run** is a **text-based adventure RPG** where the player attempts to escape a demonic dungeon while being relentlessly harassed by fiends and monsters from the abyss.  
You can choose between two unique playstyles — **Runner** or **Walker** — and survive through **turn-based combat**, **branching storylines**, and **procedural encounters** that change every playthrough.

Your goal: **survive, level up, and escape the dungeon alive.**

---

## ⚔️ Key Features

### 🎭 Character Creation
- Choose between **Runner** (fast, evasive, agile) or **Walker** (tough, strong, defensive).  
- Each class features unique stats:
  - **Strength**, **Agility**, and **Magic** influence attacks, defense, and item use.  
- Gain experience and **level up** to increase your stats and restore full health.

### 🌍 Story & Progression
- Battle through **multi-stage dungeon levels**:
  1. *The Blood Halls*  
  2. *The Abyss Gate*  
  3. *The Final Rift*  
- Each level features unique enemies, narrative text, and choices that affect gameplay.

### 💀 Combat System
- Turn-based combat with classic RPG options:
  - **Attack** – deal damage with weapons or fists.  
  - **Defend** – reduce incoming damage by half for one turn.  
  - **Use Item** – heal, buff, or equip new weapons.  
  - **Run** – attempt to escape combat (success depends on Agility).  
- Critical hits, dodging, and random outcomes add unpredictability.

### 🎒 Inventory & Items
- Collect items like:
  - **Soul Tonics** (healing potions)
  - **Infernal Blades** (boost attack)
  - **Warded Amulets** (reduce damage)  
- Equip, use, or discard items strategically to survive.

### 🧠 Branching Choices & Endings
- Story decisions shape your fate:
  - Befriend or destroy demons.
  - Choose mercy or revenge.
- Your outcomes determine one of multiple **unique endings**.

### ⚠️ Error Handling
- Handles invalid inputs gracefully (e.g., typing the wrong number won’t crash the game).  
- Prevents game-breaking states like negative health or empty inventory errors.

---

## 💾 Installation & Setup

### 🧰 Requirements
- **Python 3.8+**
- No external dependencies required (pure Python standard library).

### 🔧 Setup Instructions
1. **Clone or Download** the repository:
   ```bash
   git clone https://github.com/YourUsername/HellsRun.git
   cd HellsRun
   ```
2. **Run the game:**
   ```bash
   python hells_run.py
   ```
3. The game starts immediately in your terminal.

---

## 🎮 Gameplay Guide

### 🕹️ Basic Commands (during combat)
| Command | Action |
|----------|--------|
| `1` | Attack enemy |
| `2` | Defend (halve next damage) |
| `3` | Use an item from inventory |
| `4` | Attempt to run from battle |

### 🧍 Player Classes
| Class | Strength | Agility | Magic | Health | Dodge | Resistance |
|--------|-----------|----------|--------|----------|--------------|
| **Runner** | 8 | 15 | 7 | 80 | High | Low |
| **Walker** | 12 | 7 | 11 | 120 | Low | High |

---

## 🩸 Tips for Survival
- Use **Soul Tonics** often — healing mid-fight can save your life.
- **Watch enemy patterns** — tougher demons use special attacks more frequently.
- **Don’t hoard items** — use them strategically between fights.
- **Explore both class types** to discover alternate story paths.

---

## 🏁 Win Condition
Survive all three dungeon levels and escape through the **Final Rift**.  
Your final outcome depends on your choices — escape as a survivor, a hero… or something far darker.

---

## ⚙️ File Structure
```
HellsRun/
│
├── hells_run.py        # Main game file
├── README.md           # Game overview and instructions
└── assets/             # (Optional future expansion: sound, ASCII art, etc.)
```

---

## 🧩 Future Enhancements
- Add ASCII art for enemies and environments.  
- Include a save/load system.  
- Expand item crafting and weapon enchantments.  
- Introduce more branching storylines and randomized events.

---

## 📜 License
This project is licensed under the **MIT License** — free to use, modify, and expand for educational or creative purposes.
