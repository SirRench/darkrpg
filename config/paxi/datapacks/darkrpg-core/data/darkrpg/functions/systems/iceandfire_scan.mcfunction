scoreboard players set #age darkrpg.temp 0
execute store result score #age darkrpg.temp run data get entity @e[type=iceandfire:fire_dragon,distance=..64,sort=nearest,limit=1] AgeTicks
execute if score #age darkrpg.temp matches 1200000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage3
execute if score #age darkrpg.temp matches 2400000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage5
scoreboard players set #age darkrpg.temp 0
execute store result score #age darkrpg.temp run data get entity @e[type=iceandfire:ice_dragon,distance=..64,sort=nearest,limit=1] AgeTicks
execute if score #age darkrpg.temp matches 1200000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage3
execute if score #age darkrpg.temp matches 2400000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage5
scoreboard players set #age darkrpg.temp 0
execute store result score #age darkrpg.temp run data get entity @e[type=iceandfire:lightning_dragon,distance=..64,sort=nearest,limit=1] AgeTicks
execute if score #age darkrpg.temp matches 1200000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage3
execute if score #age darkrpg.temp matches 2400000.. run advancement grant @s only darkrpg:iceandfire/dragon_stage5
