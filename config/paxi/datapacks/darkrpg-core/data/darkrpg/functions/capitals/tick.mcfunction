scoreboard players set @s darkrpg.capzone 0
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-400,dx=800,z=-2200,dz=800] run scoreboard players set @s darkrpg.capzone 1
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=1400,dx=800,z=-400,dz=800] run scoreboard players set @s darkrpg.capzone 1
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-2200,dx=800,z=-400,dz=800] run scoreboard players set @s darkrpg.capzone 1
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-1400,dx=2800,z=-3000,dz=2600] if score #built_north darkrpg.state matches 0 run function darkrpg:capitals/start_north
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=400,dx=2600,z=-2600,dz=5200] if score #built_east darkrpg.state matches 0 run function darkrpg:capitals/start_east
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-3000,dx=2600,z=-2600,dz=5200] if score #built_west darkrpg.state matches 0 run function darkrpg:capitals/start_west
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-208,dx=416,z=-2008,dz=416] run function darkrpg:capitals/arrive_north
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=1592,dx=416,z=-208,dz=416] run function darkrpg:capitals/arrive_east
execute positioned 0 0 0 if entity @s[y=-64,dy=384,x=-2008,dx=416,z=-208,dz=416] run function darkrpg:capitals/arrive_west
