scoreboard players operation #last_day darkrpg.state = #day darkrpg.state
execute as @a[scores={darkrpg.wanted=4..}] run function darkrpg:crime/arrest
execute as @a[scores={darkrpg.wanted=1..3}] run function darkrpg:crime/fine
