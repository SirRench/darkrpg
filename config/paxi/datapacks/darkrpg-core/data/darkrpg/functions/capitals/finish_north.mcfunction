scoreboard players set #cap_ok darkrpg.state 0
execute at @e[tag=cap_probe_north,limit=1] store success score #cap_ok darkrpg.state run place jigsaw fortified_towns:fortress_citystart fortified_towns:fortress_city_lower 7 ~ ~ ~
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_north,limit=1] run function darkrpg:capitals/cleanup_north
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_north,limit=1] run function darkrpg:capitals/center_north
execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_north,limit=1] run function darkrpg:capitals/city_north
execute if score #cap_ok darkrpg.state matches 1 run scoreboard players set #built_north darkrpg.state 1
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -192 -2000 192 -1936
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -192 -1920 192 -1856
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -192 -1840 192 -1776
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -192 -1760 192 -1696
execute if score #cap_ok darkrpg.state matches 1 run forceload remove -192 -1680 192 -1616
execute if score #cap_ok darkrpg.state matches 1 run kill @e[tag=cap_probe_north]
execute if score #cap_ok darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"gold"},{"text":"Столица Северовенец возведена.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run scoreboard players set #built_north darkrpg.state 3
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run forceload remove -192 -2000 192 -1936
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run forceload remove -192 -1920 192 -1856
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run forceload remove -192 -1840 192 -1776
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run forceload remove -192 -1760 192 -1696
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run forceload remove -192 -1680 192 -1616
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run kill @e[tag=cap_probe_north]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"red"},{"text":"Не удалось возвести столицу Северовенец — проверьте latest.log.","color":"gray"}]
execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_north darkrpg.state matches 0 run function darkrpg:capitals/fallback_north
