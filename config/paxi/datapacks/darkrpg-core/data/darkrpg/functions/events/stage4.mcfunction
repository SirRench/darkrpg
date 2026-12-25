scoreboard players set #event_timer darkrpg.state 0
scoreboard players operation #dm darkrpg.temp = #day darkrpg.state
scoreboard players operation #dm darkrpg.temp %= #three darkrpg.state
scoreboard players operation #dm2 darkrpg.temp = #day darkrpg.state
scoreboard players operation #dm2 darkrpg.temp %= #two darkrpg.state
scoreboard players operation #dm4 darkrpg.temp = #day darkrpg.state
scoreboard players operation #dm4 darkrpg.temp %= #four darkrpg.state
execute if score #dm darkrpg.temp matches 0 if score #dm2 darkrpg.temp matches 0 run function darkrpg:events/bandits_elite
execute if score #dm darkrpg.temp matches 0 unless score #dm2 darkrpg.temp matches 0 run function darkrpg:events/undead_elite
execute unless score #dm darkrpg.temp matches 0 if score #dm4 darkrpg.temp matches 0 run function darkrpg:events/dragon
execute unless score #dm darkrpg.temp matches 0 unless score #dm4 darkrpg.temp matches 0 if score #dm2 darkrpg.temp matches 0 run function darkrpg:events/bandits_iron
execute unless score #dm darkrpg.temp matches 0 unless score #dm4 darkrpg.temp matches 0 unless score #dm2 darkrpg.temp matches 0 run function darkrpg:events/undead_iron
