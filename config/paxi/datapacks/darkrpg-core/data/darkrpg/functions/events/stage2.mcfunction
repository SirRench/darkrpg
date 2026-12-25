scoreboard players set #event_timer darkrpg.state 0
scoreboard players operation #dm darkrpg.temp = #day darkrpg.state
scoreboard players operation #dm darkrpg.temp %= #four darkrpg.state
execute if score #dm darkrpg.temp matches 0 run function darkrpg:events/dragon
execute unless score #dm darkrpg.temp matches 0 run function darkrpg:events/regular
