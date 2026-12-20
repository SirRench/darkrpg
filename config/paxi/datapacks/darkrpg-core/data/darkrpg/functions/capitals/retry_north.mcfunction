scoreboard players add #cap_try_north darkrpg.state 1
execute if score #cap_try_north darkrpg.state matches ..1 run schedule function darkrpg:capitals/probe_north 30t
execute if score #cap_try_north darkrpg.state matches 2.. run function darkrpg:capitals/fallback_north
