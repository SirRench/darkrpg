execute if score #season darkrpg.season matches 0 run title @a times 5 60 15
execute if score #season darkrpg.season matches 0 run title @a title {"text":"Весна","color":"green"}
execute if score #season darkrpg.season matches 1 run title @a title {"text":"Лето","color":"yellow"}
execute if score #season darkrpg.season matches 2 run title @a title {"text":"Осень","color":"gold"}
execute if score #season darkrpg.season matches 3 run title @a title {"text":"Зима","color":"aqua"}
execute if score #season darkrpg.season matches 3 run title @a subtitle {"text":"Снег и долгие ночи","color":"gray"}
scoreboard players operation #season_prev darkrpg.season = #season darkrpg.season
