execute if score @s darkrpg.guild_rank matches 1 run title @s title {"text":"Гильдия: Подмастерье","color":"gold"}
execute if score @s darkrpg.guild_rank matches 2 run title @s title {"text":"Гильдия: Разведчик","color":"gold"}
execute if score @s darkrpg.guild_rank matches 3 run title @s title {"text":"Гильдия: Офицер","color":"gold"}
execute if score @s darkrpg.guild_rank matches 4 run title @s title {"text":"Гильдия: Мастер","color":"gold"}
scoreboard players operation @s darkrpg.rank_seen = @s darkrpg.guild_rank
execute if score @s darkrpg.guild_rank matches 1.. run function darkrpg:guild/on_rank
