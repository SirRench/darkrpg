fill ~-2 ~-2 ~-2 ~8 ~4 ~3 minecraft:stone_bricks
fill ~0 ~0 ~0 ~2 ~2 ~1 minecraft:air
fill ~5 ~0 ~0 ~6 ~2 ~1 minecraft:air
setblock ~5 ~2 ~0 minecraft:lantern[hanging=true,waterlogged=false]
setblock ~1 ~2 ~1 minecraft:lantern[hanging=true,waterlogged=false]
setblock ~2 ~0 ~0 minecraft:chest[facing=west]{Items:[]}
setblock ~0 ~0 ~1 minecraft:chest[facing=east]{Items:[]}
fill ~-1 ~5 ~-1 ~1 ~13 ~1 minecraft:stone_bricks
fill ~0 ~3 ~0 ~0 ~13 ~0 minecraft:air
setblock ~0 ~0 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~1 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~2 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~3 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~4 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~5 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~6 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~7 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~8 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~9 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~10 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~11 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~12 ~0 minecraft:ladder[facing=east,waterlogged=false]
setblock ~0 ~13 ~0 minecraft:ladder[facing=east,waterlogged=false]
summon guardvillagers:guard ~1.5 ~ ~0.5 {Tags:["darkrpg_jail_guard"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,CustomNameVisible:1b,CustomName:'{"text":"Стражник","color":"gray"}'}
summon minecraft:armor_stand ~1.5 ~ ~1.5 {Tags:["darkrpg_jail_spot"],Invisible:1b,NoGravity:1b,Marker:1b,Invulnerable:1b}
