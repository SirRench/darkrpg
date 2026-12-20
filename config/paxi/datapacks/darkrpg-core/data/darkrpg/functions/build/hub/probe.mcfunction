execute if entity @e[tag=darkrpg_probe_hub,limit=1] store result entity @e[tag=darkrpg_site_hub,limit=1] Pos[1] double 1 run data get entity @e[tag=darkrpg_probe_hub,limit=1] Pos[1]
execute unless entity @e[tag=darkrpg_probe_hub,limit=1] run schedule function darkrpg:build/hub/probe 20t
execute if entity @e[tag=darkrpg_probe_hub,limit=1] run kill @e[tag=darkrpg_probe_hub]
execute if entity @e[tag=darkrpg_site_hub,limit=1] run schedule function darkrpg:build/hub/place 5t
