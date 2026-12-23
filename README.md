# Forgefall — The Hollow King (Merged Edition)

![Forgefall 8-bit cover](forgefall-cover-8bit.jpg)

A browser-based WebGL dungeon crawler built in a single self-contained HTML file (with embedded 4-layer adaptive audio score, *The Bells Below*). Choose from 6 heroes, battle across 20 interconnected chambers, smash destructible props, collect Green/Blue/Gold gear and weapon drops, trade with dungeon folk, and take on The Warden.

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
- **Toggle Audio:** `V`

## Highlights in this build
- **Merged Checkpoint 09 + Local Upgrade Pass (Passes 1–3):** flat matte gunmetal-slate UI (real colors, no orange haze), 4-layer *The Bells Below* audio, XP leveling (`Lv X`), hitstop, hurt shake, floating damage numbers, impact stars, and `0852` pause cheat panel.
- **True Melee vs. Ranged:** swinging broadsword/hammer arcs (Knight & Smith) vs. projectile heroes, plus `Tab` swapping with dropped weapons.
- **Rarity System (`Green` / `Blue` / `Gold`):** gradient drop banners, color-coded anvil upgrade cards, and hover tooltips in the organized Pause menu (**Weapons & Gear** / **Personal Upgrades**, top-right `Lv X`, bottom map seed).
- **Dungeon-to-Base Economy:** run coins start at `0` every expedition, power traders and rerolls during the run, and bank into your permanent Workshop wallet (upgrades starting at `75` coins) when the run ends.
- **Interactive 5-Slide Walkthrough, True Weapon Physics & Upgraded Enemies/Bosses (Passes 7–9):** Replaced the floating basics chip with a 5-slide **How to play** walkthrough covering **Relics/Floors (`1-1 → 2-3`)**, **The Anvil & Green/Blue/Gold tiers**, **Run Coins vs. Workshop Bank**, **Combat/Parries/Swaps**, and **Bells/Pillars/Recruits**. Locked active weapon animations to the hero grip (no double weapons!) with alternating 140° sword slashes, 3-phase overhead hammer/maul ground slams leaving cracked glowing stone craters, and coiled spear lunges. Upgraded **The Hollow King**, **The Warden / Frost Warden**, **Sun Regent**, **Tidecaller**, **Ram**, **Bomb-throwing Skeleton**, and **Guard** models + hardened `NaN` movement/lighting guards.
- **Upgraded Hero & Weapon Models (Pass 6):** Redesigned all 6 hero sprites and Roster portraits (**Knight** plume/kite shield/broadsword, **Blacksmith** braided beard/apron/rune warhammer, **Mage** tall wizard hat/astral robes/glowing crystal staff, **Rattle** carved skull/crimson sash/bone lance, **Mara** emerald hood/quiver/recurve bow, **Flint** basalt pauldrons/orbiting rune/obsidian magma maul) with roomier portrait framing, bespoke held models for all 6 dropped weapons (`Tab` swap with Green/Blue/Gold rarity glow), and richer swing/burst animations.
- **Multi-Floor Campaign (`1-1 → 1-3` & Stage 2 `2-1 → 2-3`), In-Dungeon Unlocks & Basics Tutorial (Pass 5):** Progressive floor scaling (`1-1` through `1-3` in *The Cinder Vault*, optional descent to `2-1 → 2-3` *The Abyssal Sanctum* with icy-indigo lighting & **Frost Warden** finale), glowing Floor Descent Portals (`[E]` or walk in), permanent in-dungeon Wanderer hero recruits (`Rattle`, `Mara`, `Flint` via `[E]` + `+15 run coins`, keeping legacy Crew Log unlocks), minimal skippable 3-step basics tutorial (`Move`, `Attack`, `Dash` + `Skip` / `Replay Basics`), and `Next Floor` debug cheat (`0852`).
- **Cinematic Boss Fights & Pass 4 Combat Upgrades:** 4 destructible stone cover pillars (3 damage states + shatter rubble + real projectile blocking) placed cleanly off floor vents, dynamic boss arena lighting (perimeter vignette, flickering corner torch pools, moving player lantern halo, phase-shifted boss aura), escalated screen shake & impact flashes (all honoring `prefers-reduced-motion`), entrance title banners, skirmisher AI for Bomb-throwing Skeletons (with `bombWind` telegraph & melee bomb deflection!), capped simultaneous melee attackers, voice-capped material foley cue bank (`ffFoley`), frosted glass HUD plaques with live XP bar, accessible `:focus-visible` outlines, and zero-scrollbar desktop framing.
- **Dungeon Additions:** Bomb-throwing Skeletons, non-overlapping timed spike grates, bobbing 8-bit `[E]` prompts, enlarged live minimap, distinct trader stall art (Nell / Ivo / Bran), dramatic boss death sequence, and redesigned 3×2 Victory/Defeat summary card.

## Files
- `Forgefall.html` — The full merged WebGL game (single-file build with embedded audio)
- `forgefall-cover-8bit.jpg` — 8-bit cover artwork
- `Smokey.blend` — Blender model file
