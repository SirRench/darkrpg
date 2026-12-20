tag @s add darkrpg_finale_done
title @s times 10 90 20
title @s title {"text":"Печать гильдии","color":"gold"}
title @s subtitle {"text":"Финал. Пламя над бездной","color":"gray"}
tellraw @s [{"text":"[Дух основателя] ","color":"gold"},{"text":"Ты дошёл до конца. Печать снята — гильдия снова живёт, а её пламя больше не погаснет.","color":"gray"}]
tellraw @s [{"text":"[Дух основателя] ","color":"aqua"},{"text":"Орден пал не от меча, а от гордыни. Ты вернул доверие корон, собрал очаги и доказал, что очаг важнее короны.","color":"gray"}]
tellraw @s [{"text":"[Дух основателя] ","color":"aqua"},{"text":"Пусть очаг горит для тех, кто придёт после тебя. Спасибо, Мастер гильдии.","color":"gray"}]
execute at @s run easy_npc preset import_new data darkrpg:easy_npc/preset/spirit_founder.npc.snbt ~2 ~ ~2
give @s coinsje:gold_coin 5
give @s minecraft:netherite_sword{display:{Name:'{"text":"Клинок Последнего очага","color":"gold","italic":false}',Lore:['{"text":"Награда за финал «Печати гильдии».","color":"gray","italic":false}','{"text":"Пламя ордена не погаснет.","color":"yellow","italic":false}']},Enchantments:[{id:"minecraft:sharpness",lvl:5s},{id:"minecraft:fire_aspect",lvl:2s},{id:"minecraft:unbreaking",lvl:3s},{id:"minecraft:looting",lvl:3s},{id:"minecraft:mending",lvl:1s}]}
give @s minecraft:written_book{title:"Печать гильдии. Последние слова",author:"Дух основателя",pages:['[{"text":"ПЕЧАТЬ ГИЛЬДИИ\\n\\n","color":"gold","bold":true},{"text":"Орден пал не от меча, а от гордыни. Ты собрал разрозненные очаги, вернул доверие людей и корон и снял печать с последней двери.","color":"gray","bold":false}]','[{"text":"ПЛАМЯ НЕ ГАСНЕТ\\n\\n","color":"gold","bold":true},{"text":"Гильдия снова жива — не стенами и не гербами, а теми, кто не бросает людей в стужу. Пусть твой очаг горит для тех, кто придёт после тебя.","color":"gray","bold":false}]','[{"text":"НАСЛЕДИЕ\\n\\n","color":"aqua","bold":true},{"text":"Три короны признали тебя. Север получил защиту, Вольные города — торговлю, Древний предел — память. Ты — Мастер гильдии.","color":"gray","bold":false}]','[{"text":"КОНЕЦ И НАЧАЛО\\n\\n","color":"yellow","bold":true},{"text":"Финал истории пройден. Мир остаётся открытым: строй, торгуй, исследуй, защищай слабых. Спасибо за игру в «Последнюю гильдию».","color":"gray","bold":false}]']}
xp add @s 300 points
title @s actionbar [{"text":"Награда: Клинок Последнего очага, «Последние слова», 5 золотых и 300 опыта","color":"gold"}]
