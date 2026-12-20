scoreboard players set #built_north darkrpg.state 2
scoreboard players set #cap_fb_north darkrpg.state 0
forceload add -192 -2000 192 -1936
forceload add -192 -1920 192 -1856
forceload add -192 -1840 192 -1776
forceload add -192 -1760 192 -1696
forceload add -192 -1680 192 -1616
kill @e[tag=cap_probe_north]
summon minecraft:armor_stand 0 300 -1800 {Tags:["cap_probe_north"],Invisible:1b,NoGravity:1b,Marker:1b,Invulnerable:1b}
scoreboard players set #cap_try_north darkrpg.state 0
schedule function darkrpg:capitals/probe_north 5t
