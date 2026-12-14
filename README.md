# Other5Countess

The Paragon Countess as an Other5 character, for any Creation that wants her: her mesh, materials, IK Rig and
retargeter (`Rigs/`), portrait (`Icons/`), and her sword swings for Other5Combat's guns (`Melee/`). It needs
Other5Characters (the mannequin, and the `IK_LyraMannequin` rig every hero is retargeted from).

## What's real here, and what's a stand-in
Paragon: Countess is free on Fab, but Epic's licence doesn't let anyone share its source files, so in git her art is
**stand-ins** at the same paths (a magenta-checked mannequin), listed in `StandIns.json`. Other5's own work (the rigs,
portrait, montages and combat anim set) is real. To get the real look, use **Tools > Other5 Setup** in the Other5
Creator: it walks you through adding Paragon: Countess to your own Fab library and puts the real art in place.

## Using her
- As a skin: on your player character's **Other5CharacterSkins** component, add a skin with Retargeted Mesh
  `Characters/Heroes/Countess/Meshes/SM_Countess`, Retargeter `Rigs/RTG_Mannequin_Countess` and Hidden Material Slots
  `M03_Swords_holster`. See [Adding a character](https://other5.xyz/Creators/AddingACharacter).
- Her sword swings: set `Melee/DA_CountessCombatAnims` as **Combat Anim Set** on the character's Other5 Inventory
  component (CubeEscape does). `Docs/Scripts/SetupCountessMelee.py` remakes the montages and the set.
- Pak label: `PAL_Countess`, chunk 1101.
