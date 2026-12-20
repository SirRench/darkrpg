scoreboard players operation #dm darkrpg.temp = #day darkrpg.state
scoreboard players operation #dm darkrpg.temp %= #two darkrpg.state
execute if score #dm darkrpg.temp matches 0 run function darkrpg:events/bandits
execute unless score #dm darkrpg.temp matches 0 run function darkrpg:events/dragon
