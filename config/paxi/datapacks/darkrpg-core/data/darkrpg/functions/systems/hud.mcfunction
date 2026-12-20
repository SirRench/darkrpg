scoreboard players reset Весна darkrpg.hud
scoreboard players reset Лето darkrpg.hud
scoreboard players reset Осень darkrpg.hud
scoreboard players reset Зима darkrpg.hud
scoreboard players reset Дней_до_смены darkrpg.hud
scoreboard players operation #dseas darkrpg.temp = #sub darkrpg.state
scoreboard players operation #dseas darkrpg.temp %= #three darkrpg.state
scoreboard players operation #into darkrpg.temp = #dseas darkrpg.temp
scoreboard players operation #into darkrpg.temp *= #five darkrpg.state
scoreboard players operation #tmpday darkrpg.temp = #day darkrpg.state
scoreboard players operation #tmpday darkrpg.temp %= #five darkrpg.state
scoreboard players operation #into darkrpg.temp += #tmpday darkrpg.temp
scoreboard players set #left darkrpg.temp 15
scoreboard players operation #left darkrpg.temp -= #into darkrpg.temp
scoreboard players operation Дней_до_смены darkrpg.hud = #left darkrpg.temp
execute if score #season darkrpg.season matches 0 run scoreboard players operation Весна darkrpg.hud = #day darkrpg.state
execute if score #season darkrpg.season matches 1 run scoreboard players operation Лето darkrpg.hud = #day darkrpg.state
execute if score #season darkrpg.season matches 2 run scoreboard players operation Осень darkrpg.hud = #day darkrpg.state
execute if score #season darkrpg.season matches 3 run scoreboard players operation Зима darkrpg.hud = #day darkrpg.state
