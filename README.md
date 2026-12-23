# Forgefall — The Gatekeepers · Pass 10

![Forgefall 8-bit cover](forgefall-cover-8bit.jpg)

A six-floor WebGL dungeon crawler with an embedded four-layer soundtrack, *The Bells Below*. Follow the compass to both relics on each floor. Defeat the Warden on 1-3 to bank a win or descend into the Abyssal Sanctum and challenge the Frost Warden on 2-3.

## How to play
Open `Forgefall.html` in any modern browser (Brave, Chrome, Edge, Firefox) with WebGL enabled — no build step or local server required.

### Controls
- **Move:** `WASD`
- **Attack / Aim:** Arrow keys or Mouse
- **Dash / Parry:** `Space`
- **Interact (Traders / Moon Well / Trial Chest):** `E`
- **Swap Weapon (Primary / Equipped Drop):** `Tab`
- **Blast:** `Q`
- **Pause & Loadout:** `P` or `Esc`
- **Minimap:** `M`
- **Music, effects, reduced motion, contrast and saves** — Options

## The Gatekeepers

- New players start with Knight and Mage. Follow the first floor's ally marker, clear the room and meet the Blacksmith at the center. Existing saves keep the Blacksmith. To transfer progress across file paths, export in Options in the previous build and import here.
- Sidestep the Cinder Marshal, slip through the Bell Widow’s volleys, bait the Rime Lancer’s second dash and avoid the Storm Oracle’s lightning. The daily run stays on one floor.
- The green bar shows stamina. Dash costs 30. Every third melee attack spends 24 when available to land a heavy blow. Parries restore 16. Break shields, flank their owners or hit them during their swing.
- Use Tab or Swap to alternate weapons. Every attack fires, with bonuses at each weapon’s cadence. Mix ice and fire to shatter targets. The anvil offers eight slots, replacement choices and a coin alternative.

## Development handoff

The playable source is `Forgefall.html` on `main`. The game needs no packages. Keep the four audio strings on the `const tracks=` line intact. Before editing, compare your working copy with Git and preserve any local changes.

| Area | Functions to start with |
| --- | --- |
| Profile and saves | normalize, parseSave, saveCode |
| Floors and transitions | generate, enterRoom, ffDescendFloor, gateInfo |
| Fixed-step gameplay | step, combatClock, ffTickFx, strike, volley, captainAI |
| Equipment and recruits | pick, equip, ffPlaceRecruit |
| Visuals and controls | render, drawCaptain, ffDrawFx, combatHud, hud |

For QA only, install Python Playwright and Chromium once. From the repository root run

```sh
python -m pip install playwright
python -m playwright install chromium
python verify.py --full
```

Omit `--full` to skip the six hero campaigns. The tests use isolated profiles and simulated inputs. Campaigns use seed 857. They check progression, not player difficulty or GPU speed. Before release, test on a real phone and a hardware-accelerated desktop, including simultaneous move, aim and dash, and adjust sustain after human playtests.

## Features retained from earlier passes
- **Merged Checkpoint 09 + Local Upgrade Pass (Passes 1–3):** flat matte gunmetal-slate UI (real colors, no orange haze), 4-layer *The Bells Below* audio, XP leveling (`Lv X`), hitstop, hurt shake, floating damage numbers, impact stars, and `0852` pause cheat panel.
- **True Melee vs. Ranged:** swinging broadsword/hammer arcs (Knight & Smith) vs. projectile heroes, plus `Tab` swapping with dropped weapons.
- **Rarity System (`Green` / `Blue` / `Gold`):** gradient drop banners, color-coded anvil upgrade cards, and hover tooltips in the organized Pause menu (**Weapons & Gear** / **Personal Upgrades**, top-right `Lv X`, bottom map seed).
- **Dungeon-to-Base Economy:** run coins start at `0` every expedition, power traders and rerolls during the run, and bank into your permanent Workshop wallet (upgrades starting at `75` coins) when the run ends.
- **Interactive 5-Slide Walkthrough, True Weapon Physics & Upgraded Enemies/Bosses (Passes 7–9):** Replaced the floating basics chip with a 5-slide **How to play** walkthrough covering **Relics/Floors (`1-1 → 2-3`)**, **The Anvil & Green/Blue/Gold tiers**, **Run Coins vs. Workshop Bank**, **Combat/Parries/Swaps**, and **Bells/Pillars/Recruits**. Locked active weapon animations to the hero grip (no double weapons!) with alternating 140° sword slashes, 3-phase overhead hammer/maul ground slams leaving cracked glowing stone craters, and coiled spear lunges. Upgraded **The Hollow King**, **The Warden / Frost Warden**, **Sun Regent**, **Tidecaller**, **Ram**, **Bomb-throwing Skeleton**, and **Guard** models + hardened `NaN` movement/lighting guards.
- **Upgraded Hero & Weapon Models (Pass 6):** Redesigned all 6 hero sprites and Roster portraits (**Knight** plume/kite shield/broadsword, **Blacksmith** braided beard/apron/rune warhammer, **Mage** tall wizard hat/astral robes/glowing crystal staff, **Rattle** carved skull/crimson sash/bone lance, **Mara** emerald hood/quiver/recurve bow, **Flint** basalt pauldrons/orbiting rune/obsidian magma maul) with roomier portrait framing, bespoke held models for all 6 dropped weapons (`Tab` swap with Green/Blue/Gold rarity glow), and richer swing/burst animations.
- **Campaign** — Descent portals, an optional second stage, wanderers and a skippable five-page guide.
- **Cinematic Boss Fights & Pass 4 Combat Upgrades:** 4 destructible stone cover pillars (3 damage states + shatter rubble + real projectile blocking) placed cleanly off floor vents, dynamic boss arena lighting (perimeter vignette, flickering corner torch pools, moving player lantern halo, phase-shifted boss aura), escalated screen shake & impact flashes (all honoring `prefers-reduced-motion`), entrance title banners, skirmisher AI for Bomb-throwing Skeletons (with `bombWind` telegraph & melee bomb deflection!), capped simultaneous melee attackers, voice-capped material foley cue bank (`ffFoley`), frosted glass HUD plaques with live XP bar, accessible `:focus-visible` outlines, and zero-scrollbar desktop framing.
- **Dungeon Additions:** Bomb-throwing Skeletons, non-overlapping timed spike grates, bobbing 8-bit `[E]` prompts, enlarged live minimap, distinct trader stall art (Nell / Ivo / Bran), dramatic boss death sequence, and redesigned 3×2 Victory/Defeat summary card.

## Files
- `Forgefall.html` — The full merged WebGL game (single-file build with embedded audio)
- `forgefall-cover-8bit.jpg` — 8-bit cover artwork
- `Smokey.blend` — Blender model file
