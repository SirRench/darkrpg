scoreboard objectives add darkrpg.state dummy
scoreboard objectives add darkrpg.season dummy
scoreboard players set #one darkrpg.state 1
scoreboard players set #two darkrpg.state 2
scoreboard players set #three darkrpg.state 3
scoreboard players set #four darkrpg.state 4
scoreboard players set #five darkrpg.state 5
scoreboard players set #eight darkrpg.state 8
scoreboard players set #twelve darkrpg.state 12
execute unless score #base_y darkrpg.state matches -2147483648..2147483647 run scoreboard players set #base_y darkrpg.state -1
execute unless score #init_done darkrpg.state matches -2147483648..2147483647 run scoreboard players set #init_done darkrpg.state 0
execute unless score #built_hub darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_hub darkrpg.state 0
scoreboard players set #timer darkrpg.state 0
scoreboard players set #parity darkrpg.state 0
worldborder center 0 0
worldborder set 10000
worldborder warning distance 25
worldborder damage buffer 8
worldborder damage amount 0.4
scoreboard objectives add darkrpg.story dummy
scoreboard players set #season_prev darkrpg.season -1
scoreboard players set #chapter darkrpg.story 0
scoreboard players set #last_day darkrpg.state 0
scoreboard objectives add darkrpg.temp dummy
scoreboard objectives add darkrpg.sleep minecraft.custom:minecraft.sleep_in_bed
scoreboard players set #nine darkrpg.state 9
scoreboard players set #ten darkrpg.state 10
scoreboard players set #fifteen darkrpg.state 15
scoreboard players set #sixtyfour darkrpg.state 64
scoreboard players set #eightyone darkrpg.state 81
scoreboard players set #event_timer darkrpg.state 0
scoreboard objectives add darkrpg.hud dummy
scoreboard objectives modify darkrpg.hud displayname {"text":"Гильдия","color":"gold"}
scoreboard objectives setdisplay sidebar darkrpg.hud
scoreboard players reset #hud_temp darkrpg.hud
scoreboard players reset #hud_left darkrpg.hud
scoreboard players reset Зима·тепло darkrpg.hud
scoreboard players reset Зима·прохладно darkrpg.hud
scoreboard players reset Зима·зябко darkrpg.hud
scoreboard players reset Зима·холодно darkrpg.hud
scoreboard players reset Зима·переохлаждение darkrpg.hud
scoreboard players reset Весна·тепло darkrpg.hud
scoreboard players reset Весна·прохладно darkrpg.hud
scoreboard players reset Весна·зябко darkrpg.hud
scoreboard players reset Весна·холодно darkrpg.hud
scoreboard players reset Весна·переохлаждение darkrpg.hud
scoreboard players reset Лето·тепло darkrpg.hud
scoreboard players reset Лето·прохладно darkrpg.hud
scoreboard players reset Лето·зябко darkrpg.hud
scoreboard players reset Лето·холодно darkrpg.hud
scoreboard players reset Лето·переохлаждение darkrpg.hud
scoreboard players reset Осень·тепло darkrpg.hud
scoreboard players reset Осень·прохладно darkrpg.hud
scoreboard players reset Осень·зябко darkrpg.hud
scoreboard players reset Осень·холодно darkrpg.hud
scoreboard players reset Осень·переохлаждение darkrpg.hud
scoreboard objectives add darkrpg.cd_buyer dummy
scoreboard objectives add darkrpg.play_day dummy
scoreboard objectives add darkrpg.play_age dummy
scoreboard objectives add darkrpg.cd_dragon dummy
scoreboard objectives add darkrpg.hostile_kills dummy
scoreboard objectives add darkrpg.k_zombie minecraft.killed:minecraft.zombie
scoreboard objectives add darkrpg.k_skeleton minecraft.killed:minecraft.skeleton
scoreboard objectives add darkrpg.k_spider minecraft.killed:minecraft.spider
scoreboard objectives add darkrpg.k_creeper minecraft.killed:minecraft.creeper
scoreboard objectives add darkrpg.k_drowned minecraft.killed:minecraft.drowned
scoreboard objectives add darkrpg.k_husk minecraft.killed:minecraft.husk
scoreboard objectives add darkrpg.k_stray minecraft.killed:minecraft.stray
scoreboard objectives add darkrpg.k_witch minecraft.killed:minecraft.witch
scoreboard objectives add darkrpg.k_pillager minecraft.killed:minecraft.pillager
scoreboard objectives add darkrpg.k_vindicator minecraft.killed:minecraft.vindicator
scoreboard objectives add darkrpg.k_evoker minecraft.killed:minecraft.evoker
scoreboard objectives add darkrpg.k_ravager minecraft.killed:minecraft.ravager
scoreboard objectives add darkrpg.k_phantom minecraft.killed:minecraft.phantom
scoreboard objectives add darkrpg.k_slime minecraft.killed:minecraft.slime
scoreboard objectives add darkrpg.k_mcube minecraft.killed:minecraft.magma_cube
scoreboard objectives add darkrpg.k_blaze minecraft.killed:minecraft.blaze
scoreboard objectives add darkrpg.k_ghast minecraft.killed:minecraft.ghast
scoreboard objectives add darkrpg.k_wskel minecraft.killed:minecraft.wither_skeleton
scoreboard objectives add darkrpg.k_enderman minecraft.killed:minecraft.enderman
scoreboard objectives add darkrpg.k_silverfish minecraft.killed:minecraft.silverfish
scoreboard objectives add darkrpg.k_cspider minecraft.killed:minecraft.cave_spider
scoreboard objectives add darkrpg.k_zvil minecraft.killed:minecraft.zombie_villager
scoreboard objectives add darkrpg.k_zpig minecraft.killed:minecraft.zombified_piglin
scoreboard objectives add darkrpg.k_pbrute minecraft.killed:minecraft.piglin_brute
scoreboard objectives add darkrpg.k_hoglin minecraft.killed:minecraft.hoglin
scoreboard objectives add darkrpg.k_zoglin minecraft.killed:minecraft.zoglin
scoreboard objectives add darkrpg.k_guardian minecraft.killed:minecraft.guardian
scoreboard objectives add darkrpg.k_eguard minecraft.killed:minecraft.elder_guardian
scoreboard objectives add darkrpg.k_shulker minecraft.killed:minecraft.shulker
scoreboard objectives add darkrpg.k_vex minecraft.killed:minecraft.vex
scoreboard objectives add darkrpg.k_illusioner minecraft.killed:minecraft.illusioner
scoreboard objectives add darkrpg.k_wither minecraft.killed:minecraft.wither
scoreboard objectives add darkrpg.k_ender_dragon minecraft.killed:minecraft.ender_dragon
scoreboard objectives add darkrpg.deaths deathCount
scoreboard objectives add darkrpg.deaths_seen dummy
scoreboard objectives add darkrpg.calm dummy
scoreboard objectives add darkrpg.camp dummy
scoreboard players add #buyer darkrpg.camp 0
scoreboard players add #banker darkrpg.camp 0
scoreboard players add #stable darkrpg.camp 0
scoreboard players add #healer darkrpg.camp 0
scoreboard players add #smith darkrpg.camp 0
scoreboard players add #scribe darkrpg.camp 0
scoreboard players add #alchemist darkrpg.camp 0
scoreboard players add #cook darkrpg.camp 0
scoreboard players add #trainer darkrpg.camp 0
scoreboard players add #dragonkeeper darkrpg.camp 0
