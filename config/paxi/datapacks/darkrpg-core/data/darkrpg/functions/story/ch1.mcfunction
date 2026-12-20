scoreboard players set #chapter darkrpg.story 1
title @a times 10 90 20
title @a title {"text":"Последняя гильдия","color":"gold"}
title @a subtitle {"text":"Глава I. Пепел и очаг","color":"gray"}
tellraw @a [{"text":"[Гильдия] ","color":"gold"},{"text":"Ты вернулся в «Последний очаг» — всё, что осталось от ордена авантюристов. Зима уже пришла — береги тепло и не выходи в ночь без огня.","color":"gray"}]
schedule function darkrpg:story/ch1b 120t
