scoreboard players set @s darkrpg.sleep 0
execute if score @s darkrpg.capzone matches 1 if score @s darkrpg.wanted matches 3.. run function darkrpg:housing/inn_refuse_wanted
execute if score @s darkrpg.capzone matches 1 if score @s darkrpg.wanted matches ..2 unless data entity @s Inventory[{id:"minecraft:paper",tag:{RoomKey:1b}}] run function darkrpg:housing/inn_refuse_nokey
execute if score @s darkrpg.capzone matches 1 if score @s darkrpg.wanted matches ..2 if data entity @s Inventory[{id:"minecraft:paper",tag:{RoomKey:1b}}] run function darkrpg:housing/inn_grant
