execute as @a[tag=!darkrpg.joined] run function darkrpg:player/first_join
# 8.5 timer
scoreboard players add #timer darkrpg.state 1
execute if score #timer darkrpg.state matches 20.. run function darkrpg:systems/second
