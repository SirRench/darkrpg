tag @s add darkrpg_jailed
scoreboard players set @s darkrpg.jail 30
kill @e[tag=darkrpg_jail_spot]
kill @e[tag=darkrpg_jail_guard]
execute at @s align xyz positioned ~ ~-14 ~ run function darkrpg:crime/jail_build
execute at @s align xyz run function darkrpg:crime/stash_and_tp
title @s times 5 70 15
title @s title {"text":"Тюрьма","color":"red"}
title @s subtitle {"text":"Вы арестованы. 30 секунд в камере.","color":"gray"}
tellraw @s [{"text":"[Стража] ","color":"red"},{"text":"Вы арестованы! Вещи изъяты и лежат в сундуках. Через 30 секунд вы выйдете к стражнику — заберите снаряжение и поднимитесь по лестнице.","color":"gray"}]
