# Countess's sword swings for Other5Combat's guns (rerunnable): the montages in /Other5Countess/Melee and
# DA_CountessCombatAnims, the combat anim set that gives them to the pistol, rifle and shotgun. Set it as Combat Anim Set
# on a character's Other5 Inventory component (CubeEscape's player does) and it swings as Other5 did before Dec 2026.
# Same swings and timing Other5Combat's SetupGunMelee.py used to make:
#   AM_Countess_Pistol_Whip       Primary_Attack_B_Normal, full body: an overhand chop with a full spin
#   AM_Countess_Rifle_ButtStroke  Primary_Attack_Normal, upper body: a rising backhand (spare)
#   AM_Countess_Rifle_Crack       Primary_Attack_Normal's first 0.675 s backwards at 1.5x, upper body: the gun comes up
#                                 high and cracks down
# Run with the real art applied (Other5Library.ps1 -Apply), so the montages fit the real animations' lengths:
#   UnrealEditor-Cmd.exe <project> -run=pythonscript -script="<this file>" -unattended -nosplash -nullrhi
import unreal

Lib = unreal.EditorAssetLibrary
Tools = unreal.AssetToolsHelpers.get_asset_tools()
unreal.AssetRegistryHelpers.get_asset_registry().search_all_assets(True)

Folder = "/Other5Countess/Melee"
# Name: (animation, strike s, whoosh s, rate, slot, blend out s, clip end s (0: whole animation))
Montages = {
	"AM_Countess_Pistol_Whip": ("MM_Countess_Primary_Attack_B_Normal", 0.18, 0.08, 1.0, "DefaultSlot", 0.25, 0),
	"AM_Countess_Rifle_ButtStroke": ("MM_Countess_Primary_Attack_Normal", 0.19, 0.09, 1.0, "UpperBody", 0.25, 0),
	"AM_Countess_Rifle_Crack": ("MM_Countess_Primary_Attack_Normal", 0.19, 0.29, -1.5, "UpperBody", 0.1, 0.675),
}
Weapons = {
	"/Other5Combat/Weapons/Pistol/DA_Pistol": "AM_Countess_Pistol_Whip",
	"/Other5Combat/Weapons/Rifle/DA_Rifle": "AM_Countess_Rifle_Crack",
	"/Other5Combat/Weapons/Shotgun/DA_Shotgun": "AM_Countess_Rifle_Crack",
}
Whoosh = unreal.load_asset("/Other5Combat/Audio/Melee/SW_GunMeleeWhoosh")
Strikes = unreal.load_class(None, "/Other5Combat/Characters/Heroes/Abilities/AN_Melee.AN_Melee_C")


def log(s):
	unreal.log("SetupCountessMelee: " + s)


def Montage(Name, AnimName, Strike, WhooshTime, Rate, Slot, BlendOut, ClipEnd):
	Anim = unreal.load_asset(Folder + "/" + AnimName)
	M = unreal.load_asset(Folder + "/" + Name)
	if M is None:
		F = unreal.AnimMontageFactory()
		F.set_editor_property("source_animation", Anim)
		M = Tools.create_asset(Name, Folder, unreal.AnimMontage, F)
	for Track in ("Strike", "Sound"):
		if Track in [str(T) for T in unreal.AnimationLibrary.get_animation_notify_track_names(M)]:
			unreal.AnimationLibrary.remove_animation_notify_track(M, Track)
	Tracks = list(M.get_editor_property("slot_anim_tracks"))   # copies: change, then put back
	Track = Tracks[0]
	Track.set_editor_property("slot_name", Slot)
	AnimTrack = Track.get_editor_property("anim_track")
	Segments = list(AnimTrack.get_editor_property("anim_segments"))
	Segment = Segments[0]
	Segment.set_editor_property("anim_reference", Anim)
	Segment.set_editor_property("anim_start_time", 0.0)
	Segment.set_editor_property("anim_end_time", ClipEnd if ClipEnd > 0 else Anim.get_play_length())
	Segments[0] = Segment
	AnimTrack.set_editor_property("anim_segments", Segments)
	Track.set_editor_property("anim_track", AnimTrack)
	Tracks[0] = Track
	M.set_editor_property("slot_anim_tracks", Tracks)
	for Prop, Seconds in (("blend_in", 0.08), ("blend_out", BlendOut)):
		B = M.get_editor_property(Prop)
		B.set_editor_property("blend_time", Seconds)
		M.set_editor_property(Prop, B)
	M.set_editor_property("rate_scale", Rate)
	unreal.AnimationLibrary.add_animation_notify_track(M, "Strike")
	unreal.AnimationLibrary.add_animation_notify_event(M, "Strike", Strike, Strikes)
	if Whoosh is not None:
		unreal.AnimationLibrary.add_animation_notify_track(M, "Sound")
		N = unreal.AnimationLibrary.add_animation_notify_event(M, "Sound", WhooshTime, unreal.AnimNotify_PlaySound)
		N.set_editor_property("sound", Whoosh)
	Lib.save_loaded_asset(M, False)
	log("%s: %s, %.2f s, strike %.2f, rate %.1f, %s" % (Name, AnimName, M.get_play_length(), Strike, Rate, Slot))
	return M


Made = {Name: Montage(Name, *Args) for Name, Args in Montages.items()}
SetPath = Folder + "/DA_CountessCombatAnims"
Set = unreal.load_asset(SetPath) or Tools.create_asset("DA_CountessCombatAnims", Folder, unreal.Other5CombatAnimSet, unreal.DataAssetFactory())
Map = unreal.Map(unreal.Other5WeaponData, unreal.AnimMontage)
for Weapon, Name in Weapons.items():
	Map[unreal.load_asset(Weapon)] = Made[Name]
Set.set_editor_property("melee_montages", Map)
Lib.save_loaded_asset(Set, False)
log("DA_CountessCombatAnims: %d weapons" % len(Map))
