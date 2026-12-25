execute as @e[tag=darkrpg_service_npc] run kill @s
execute if score #smith darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_smith,distance=..96] run function darkrpg:services/spawn_smith
execute if score #healer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_healer,distance=..96] run function darkrpg:services/spawn_healer
execute if score #stable darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_stable,distance=..96] run function darkrpg:services/spawn_stable
execute if score #banker darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_banker,distance=..96] run function darkrpg:services/spawn_banker
execute if score #scribe darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_scribe,distance=..96] run function darkrpg:services/spawn_scribe
execute if score #alchemist darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_alchemist,distance=..96] run function darkrpg:services/spawn_alchemist
execute if score #cook darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_cook,distance=..96] run function darkrpg:services/spawn_cook
execute if score #dragonkeeper darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_dragonkeeper,distance=..96] run function darkrpg:services/spawn_dragonkeeper
execute if score #trainer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_trainer,distance=..96] run function darkrpg:services/spawn_trainer
function darkrpg:services/markers
