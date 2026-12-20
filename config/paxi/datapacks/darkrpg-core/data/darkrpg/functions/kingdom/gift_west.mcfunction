tag @s add darkrpg_gift_cd
schedule function darkrpg:kingdom/clear_gift 72000t
give @s coinsje:iron_coin 1
tellraw @s [{"text":"[Дар короны] ","color":"green"},{"text":"Корона благодарит за службу: +1 железная монета.","color":"gray"}]
