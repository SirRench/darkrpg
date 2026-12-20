execute as @a[tag=darkrpg.newcomer] at @s if block ~ ~-1 ~ #darkrpg:tree run spreadplayers ~ ~ 0 96 false @s
execute as @a[tag=darkrpg.newcomer] at @s if block ~ ~-1 ~ minecraft:water run spreadplayers ~ ~ 0 96 false @s
execute as @a[tag=darkrpg.newcomer] at @s if block ~ ~-1 ~ minecraft:lava run spreadplayers ~ ~ 0 96 false @s
execute as @a[tag=darkrpg.newcomer] at @s unless block ~ ~-1 ~ #darkrpg:tree unless block ~ ~-1 ~ minecraft:water unless block ~ ~-1 ~ minecraft:lava run function darkrpg:camp/build
