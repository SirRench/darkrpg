# Only tamed dragons of the player count (Owner set): wild dragons spawn already aged (stage 3-5) and falsely completed the quest.
execute as @e[type=iceandfire:fire_dragon,distance=..64] if data entity @s Owner run function darkrpg:systems/iceandfire_age
execute as @e[type=iceandfire:ice_dragon,distance=..64] if data entity @s Owner run function darkrpg:systems/iceandfire_age
execute as @e[type=iceandfire:lightning_dragon,distance=..64] if data entity @s Owner run function darkrpg:systems/iceandfire_age
