scoreboard players set #built_east darkrpg.state 2
scoreboard players set #cap_fb_east darkrpg.state 0
forceload add 1600 -192 1984 -128
forceload add 1600 -112 1984 -48
forceload add 1600 -32 1984 32
forceload add 1600 48 1984 112
forceload add 1600 128 1984 192
kill @e[tag=cap_probe_east]
summon minecraft:armor_stand 1800 300 0 {Tags:["cap_probe_east"],Invisible:1b,NoGravity:1b,Marker:1b,Invulnerable:1b}
scoreboard players set #cap_try_east darkrpg.state 0
schedule function darkrpg:capitals/probe_east 5t
