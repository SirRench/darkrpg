scoreboard players set #cap_ok darkrpg.state 0
execute at @e[tag=cap_probe_west,limit=1] store success score #cap_ok darkrpg.state run place jigsaw fortified_towns:fortress_citystart fortified_towns:fortress_city_lower 7 ~ ~ ~
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_west,limit=1] run function darkrpg:capitals/cleanup_west
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_west,limit=1] run function darkrpg:capitals/center_west
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_west,limit=1] run function darkrpg:capitals/city_west
execute if score #cap_ok darkrpg.state matches 1 run scoreboard players set #built_west darkrpg.state 1
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -2000 -192 -1616 -128
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -2000 -112 -1616 -48
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -2000 -32 -1616 32
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -2000 48 -1616 112
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -2000 128 -1616 192
execute if score #cap_ok darkrpg.state matches 1 run kill @e[tag=cap_probe_west]
execute if score #cap_ok darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"gold"},{"text":"Столица Древлелес возведена.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run scoreboard players set #built_west darkrpg.state 3
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run forceload remove -2000 -192 -1616 -128
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run forceload remove -2000 -112 -1616 -48
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run forceload remove -2000 -32 -1616 32
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run forceload remove -2000 48 -1616 112
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run forceload remove -2000 128 -1616 192
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run kill @e[tag=cap_probe_west]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"red"},{"text":"Не удалось возвести столицу Древлелес — проверьте latest.log.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_west darkrpg.state matches 0 run function darkrpg:capitals/fallback_west
