execute unless entity @e[tag=darkrpg_site_hub,limit=1] run summon marker 0 0 0 {Tags:["darkrpg_site","darkrpg_site_hub"]}
execute store result entity @e[tag=darkrpg_site_hub,limit=1] Pos[1] double 1 run scoreboard players get #base_y darkrpg.state
execute unless entity @e[tag=darkrpg_probe_hub,limit=1] run summon armor_stand 0 250 0 {Tags:["darkrpg_probe_hub"],NoGravity:0b,Invulnerable:1b,Invisible:1b}
schedule function darkrpg:build/hub/probe 100t
