execute store result score #day darkrpg.state run time query day
execute as @a unless score @s darkrpg.play_day matches -2147483648..2147483647 run scoreboard players operation @s darkrpg.play_day = #day darkrpg.state
execute as @a run scoreboard players operation @s darkrpg.play_age = #day darkrpg.state
execute as @a run scoreboard players operation @s darkrpg.play_age -= @s darkrpg.play_day
execute if entity @a[scores={darkrpg.play_age=5..}] run gamerule doPatrolSpawning true
execute if entity @a[scores={darkrpg.play_age=0..4}] unless entity @a[scores={darkrpg.play_age=5..}] run gamerule doPatrolSpawning false
