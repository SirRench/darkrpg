tag @s add darkrpg.joined
execute if score #base_y darkrpg.state matches -1 run function darkrpg:player/init_world
spreadplayers ~ ~ 0 96 false @s
tag @s add darkrpg.newcomer
schedule function darkrpg:camp/locate 5t
