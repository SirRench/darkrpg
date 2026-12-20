scoreboard players set #built_west darkrpg.state 2
scoreboard players set #cap_fb_west darkrpg.state 0
forceload add -2000 -192 -1616 -128
forceload add -2000 -112 -1616 -48
forceload add -2000 -32 -1616 32
forceload add -2000 48 -1616 112
forceload add -2000 128 -1616 192
kill @e[tag=cap_probe_west]
summon minecraft:armor_stand -1800 300 0 {Tags:["cap_probe_west"],Invisible:1b,NoGravity:1b,Marker:1b,Invulnerable:1b}
scoreboard players set #cap_try_west darkrpg.state 0
schedule function darkrpg:capitals/probe_west 5t
