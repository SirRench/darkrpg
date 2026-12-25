# Called as the dragon (position stays at the player).
# AgeTicks: 50 days = 1200000 (stage 3), 100 days = 2400000 (stage 5).
scoreboard players set #age darkrpg.temp 0
execute store result score #age darkrpg.temp run data get entity @s AgeTicks
execute if score #age darkrpg.temp matches 1200000.. run advancement grant @p[distance=..64] only darkrpg:iceandfire/dragon_stage3
execute if score #age darkrpg.temp matches 2400000.. run advancement grant @p[distance=..64] only darkrpg:iceandfire/dragon_stage5
