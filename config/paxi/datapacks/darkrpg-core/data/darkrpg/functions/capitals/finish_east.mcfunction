scoreboard players set #cap_ok darkrpg.state 0
execute at @e[tag=cap_probe_east,limit=1] store success score #cap_ok darkrpg.state run place jigsaw fortified_towns:fortress_citystart fortified_towns:fortress_city_lower 7 ~ ~ ~
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_east,limit=1] run function darkrpg:capitals/cleanup_east
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_east,limit=1] run function darkrpg:capitals/center_east
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_east,limit=1] run function darkrpg:capitals/city_east
execute if score #cap_ok darkrpg.state matches 1 run scoreboard players set #built_east darkrpg.state 1
execute if score #cap_ok darkrpg.state matches 1 run forceload remove 1600 -192 1984 -128
execute if score #cap_ok darkrpg.state matches 1 run forceload remove 1600 -112 1984 -48
execute if score #cap_ok darkrpg.state matches 1 run forceload remove 1600 -32 1984 32
execute if score #cap_ok darkrpg.state matches 1 run forceload remove 1600 48 1984 112
execute if score #cap_ok darkrpg.state matches 1 run forceload remove 1600 128 1984 192
execute if score #cap_ok darkrpg.state matches 1 run kill @e[tag=cap_probe_east]
execute if score #cap_ok darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"gold"},{"text":"Столица Вольноград возведена.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run scoreboard players set #built_east darkrpg.state 3
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run forceload remove 1600 -192 1984 -128
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run forceload remove 1600 -112 1984 -48
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run forceload remove 1600 -32 1984 32
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run forceload remove 1600 48 1984 112
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run forceload remove 1600 128 1984 192
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run kill @e[tag=cap_probe_east]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"red"},{"text":"Не удалось возвести столицу Вольноград — проверьте latest.log.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_east darkrpg.state matches 0 run function darkrpg:capitals/fallback_east
