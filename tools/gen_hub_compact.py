# -*- coding: utf-8 -*-
import os, sys, json, shutil, glob, importlib.util
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
TMP=os.path.join(os.environ['TEMP'],'mc-darkrpg-check')
spec=importlib.util.spec_from_file_location('g', os.path.join(TMP,'gen_8_1_world.py')); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
Vox=g.Vox; stair=g.stair; door_pair=g.door_pair; fn=g.fn; fill_boxes=g.fill_boxes
DP=g.DP; DIR_ST=g.DIR_ST; DIR_FN=g.DIR_FN
LN='minecraft:lantern[hanging=false,waterlogged=false]'; LNH='minecraft:lantern[hanging=true,waterlogged=false]'
CAMP=lambda f='north': f'minecraft:campfire[facing={f},lit=true,signal_fire=false,waterlogged=false]'
CHEST=lambda f='north': f'minecraft:chest[facing={f},type=single,waterlogged=false]'
BARREL='minecraft:barrel[facing=up,open=false]'; HAY='minecraft:hay_block[axis=y]'; GLASS='minecraft:glass_pane'; GRASS='minecraft:grass_block[snowy=false]'
pal=dict(g.PAL['ardenwald'])
pal.update(dict(plaster='minecraft:tuff', wall='minecraft:stone_bricks', wall_base='minecraft:cobblestone', wall_accent='minecraft:mossy_stone_bricks', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:stone_bricks', roof_stairs='minecraft:deepslate_tile_stairs', roof_block='minecraft:deepslate_tiles', ground_in='minecraft:cobblestone', ground_alt='minecraft:mossy_cobblestone', road='minecraft:dirt_path', road_alt='minecraft:stone_bricks', accent='minecraft:blue_wool', accent2='minecraft:white_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:spruce_planks', log='minecraft:spruce_log[axis=y]', wood_stairs='minecraft:spruce_stairs', door='minecraft:spruce_door', fence='minecraft:spruce_fence', sign='minecraft:spruce_wall_sign', floor='minecraft:spruce_planks', floor_alt='minecraft:stone_bricks', tree_log='minecraft:spruce_log[axis=y]', tree_leaves='minecraft:spruce_leaves[persistent=true]'))
def roof(v,x0,x1,z0,z1,y0):
    rs=pal['roof_stairs']; rb=pal['roof_block']; k=0
    while True:
        zl=z0+k; zh=z1-k
        if zl>zh: break
        for x in range(x0,x1+1):
            if zl==zh: v.set(x,y0+k,zl,rb)
            else:
                v.set(x,y0+k,zl,stair(rs,'north')); v.set(x,y0+k,zh,stair(rs,'south'))
                for z in range(zl+1,zh): v.set(x,y0+k,z,rb)
        k+=1
def pyr(v,x0,z0,x1,z1,y0):
    rs=pal['roof_stairs']; rb=pal['roof_block']; k=0
    while True:
        a0x,a0z=x0+k,z0+k; a1x,a1z=x1-k,z1-k
        if a0x>a1x or a0z>a1z: break
        y=y0+k
        for x in range(a0x,a1x+1):
            for z in range(a0z,a1z+1):
                if a0x==a1x and a0z==a1z: v.set(x,y,z,rb)
                elif x==a0x: v.set(x,y,z,stair(rs,'west'))
                elif x==a1x: v.set(x,y,z,stair(rs,'east'))
                elif z==a0z: v.set(x,y,z,stair(rs,'north'))
                elif z==a1z: v.set(x,y,z,stair(rs,'south'))
                else: v.set(x,y,z,rb)
        k+=1
    return y0+k
def tower(v,x0,z0,x1,z1,y1):
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            for y in range(1,y1+1): v.set(x,y,z,pal['wall_base'] if y<=2 else (pal['wall_accent'] if y==y1-1 else pal['wall']))
    top=pyr(v,x0,z0,x1,z1,y1+1)
    cx,cz=(x0+x1)//2,(z0+z1)//2; v.set(cx,top,cz,pal['fence']); v.set(cx,top+1,cz,LN)
def lamp(v,x,z,h=3):
    for y in range(1,h): v.set(x,y,z,pal['fence'])
    v.set(x,h,z,LN)
def tree(v,x,z,r=2,h=4):
    for dx in range(-r,r+1):
        for dz in range(-r,r+1):
            if abs(dx)+abs(dz)<=r+1: v.set(x+dx,0,z+dz,GRASS)
    g.tree(v,x,z,pal,y0=1,h=h)

def hub():
    v=Vox()
    for x in range(-32,32):
        for z in range(-32,32):
            m=max(abs(x),abs(z))
            if m<=18:
                if (-12<=x<=7 and -5<=z<=10) or (-7<=x<=-2 and z>10):
                    blk=pal['road_alt'] if ((x*3+z)%7==0) else pal['ground_in']
                elif (-17<=x<=-14 and -17<=z<=-5) or (8<=x<=17 and -4<=z<=11):
                    blk='minecraft:dirt_path' if (x+z)%3 else 'minecraft:coarse_dirt'
                else:
                    sel=((x*31+z*17)^7)%10
                    blk='minecraft:dirt_path' if sel<4 else (pal['ground_in'] if sel<6 else (pal['ground_alt'] if sel<8 else GRASS))
            elif m<=20: blk=pal['wall_base']
            else: blk=GRASS
            v.set(x,0,z,blk)
    # outer wall band 19..20, gate south x -6..-2
    for x in range(-20,21):
        for z in range(-20,21):
            m=max(abs(x),abs(z))
            if 19<=m<=20:
                if -6<=x<=-2 and z>=19: continue
                for y in range(1,6):
                    v.set(x,y,z,pal['wall_base'] if y<=2 else (pal['wall_accent'] if y==4 else pal['wall']))
                if m==20 and (x+z)%2==0: v.set(x,6,z,pal['wall_accent'])
    for dx in range(-2,3):
        for y in (5,6): v.set(-4+dx,y,20,pal['wall_accent']); v.set(-4+dx,y,19,pal['wall_accent'])
    for (tx,tz) in ((-20,-20),(17,-20),(-20,17),(17,17)): tower(v,tx,tz,tx+3,tz+3,7)
    # exit road & sign south
    for z in range(21,32):
        for dx in range(-2,3): v.set(-4+dx,0,z,pal['road'] if (z+dx)%4 else 'minecraft:gravel')
    sx,sz=1,26
    for y in (1,2,3): v.set(sx,y,sz,pal['wall'])
    v.set(sx,4,sz,pal['fence']); v.set(sx,5,sz,LN)
    v.sign(sx,3,sz+1,pal['sign']+'[facing=south,waterlogged=false]',['Города —','на карте','и в слухах',''])
    # guild hall x -13..6, z -18..-6
    x0,z0,x1,z1=-13,-18,6,-6; wh=8; dx=-4; dz=-6
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): v.set(x,0,z,pal['floor'])
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if not (x in (x0,x1) or z in (z0,z1)): continue
            corner=(x in (x0,x1) and z in (z0,z1))
            for y in range(1,wh+1):
                if corner or y in (3,8): blk=pal['log']
                elif y<=2: blk=pal['floor_alt'] if y==2 else pal['wall']
                else: blk=pal['plaster'] if not (y==5 and (x in (x0,x1) or z in (z0,z1)) and ((x+z)%4==0)) else pal['wood']
                v.set(x,y,z,blk)
    # door & windows
    lo,hi=door_pair(pal['door'],'south'); v.set(dx,1,dz,lo); v.set(dx,2,dz,hi)
    for x in range(x0+2,x1-1):
        if abs(x-dx)<=2: continue
        if (x-x0)%3==1: v.set(x,3,dz,GLASS); v.set(x,6,dz,GLASS)
        if (x-x0)%4==2: v.set(x,3,z0,GLASS); v.set(x,6,z0,GLASS)
    for z in range(z0+2,z1-1):
        if (z-z0)%3==1:
            v.set(x1,3,z,GLASS); v.set(x0,3,z,GLASS)
            if z> -12: v.set(x1,6,z,GLASS); v.set(x0,6,z,GLASS)
    # hanging guild banners outside south wall (proper wall banners, not wool panels)
    for bx in (dx-7,dx+7):
        for by in (5,6):
            v.set(bx,by,dz+1,'minecraft:red_wall_banner[facing=south]')
    v.set(dx,5,dz,pal['wood']); v.sign(dx,5,dz+1,pal['sign']+'[facing=south,waterlogged=false]',['Последний очаг','Гильдия','авантюристов',''])
    # roof (x -14..7, z -19..-5, y0=9)
    roof(v,x0-1,x1+1,z0-1,z1+1,wh+1)
    # fireplace & chimney at north wall center
    for x in range(-6,-1): 
        for y in range(1,4): v.set(x,y,z0+1,pal['wall_base'] if y==1 else pal['wall_accent'])
    for x in (-5,-4,-3):
        v.set(x,1,z0+1,CAMP('south')); v.set(x,2,z0+1,CAMP('south'))
    for x in (-5,-4,-3):
        for z in (z0,z0+1): v.fill(x,1,z,x,17,z,pal['wall'])
    v.set(-4,18,z0,CAMP('north'))
    # upper deck/gallery at y=4 over back z -17..-11 except stairwell x -12..-11,z -14..-11
    for x in range(x0+1,x1):
        for z in range(z0+1,-10):
            if x in (-12,-11) and z>=-14: continue
            v.set(x,4,z,pal['wood'])
    # stairs (solid steps) at x -12..-11 from z -10..-13 ascending north
    for i,z in enumerate(range(-10,-14,-1)):
        for x in (-12,-11):
            for y in range(1,2+i): v.set(x,y,z,pal['wood'] if y<2+i else pal['floor_alt'])
    for x in (-12,-11):
        for y in range(1,5): v.set(x,y,-14,pal['floor_alt']) if False else None
    # opening rails around stairwell on deck
    for z in range(-14,-10): v.set(-10,5,z,pal['fence'])
    for x in (-12,-11): v.set(x,5,-10,pal['fence'])
    # upper rooms partition x=-3 (door gap at z -15..-14)
    for z in range(z0+1,-10):
        if z in (-15,-14): continue
        for y in range(5,9): v.set(-3,y,z,pal['wood'])
    v.set(-3,5,-15,pal['fence']) if False else None
    # upper furniture: master's office (x -12..-4)
    v.set(-10,5,-16,pal['fence']); v.set(-10,6,-16,pal['wood_slab']+'[type=bottom]'); v.set(-10,7,-16,LN)
    v.set(-9,5,-16,pal['fence']); v.set(-9,6,-16,pal['wood_slab']+'[type=bottom]')
    v.set(-12,5,-12,'minecraft:bookshelf'); v.set(-12,6,-12,'minecraft:bookshelf'); v.set(-12,5,-11,'minecraft:bookshelf'); v.set(-12,6,-11,'minecraft:bookshelf')
    v.set(-12,5,-17,CHEST('east')); v.set(-11,5,-17,pal['barley'] if False else BARREL)
    # archive/dorm east (x -2..5): bookshelves & chests
    for z in range(-17,-11,2):
        v.set(5,5,z,'minecraft:bookshelf'); v.set(5,6,z,'minecraft:bookshelf')
    v.set(0,5,-17,CHEST('south')); v.set(1,5,-17,CHEST('south')); v.set(4,5,-17,BARREL)
    v.set(-8,8,-14,LNH); v.set(1,8,-14,LNH)
    # ground floor main hall (z -17..-10, under deck ceiling y4 -> lanterns y3)
    # tables: A x -11..-7 at z -13/-14 top y2, legs y1
    for (tx0,tx1,tz) in ((-11,-7,-13),(0,4,-13)):
        for x in range(tx0,tx1+1):
            v.set(x,1,tz,pal['wood_slab']+'[type=bottom]') if False else None
            for tz2 in (tz,tz-1): v.set(x,1,tz2,pal['fence']) if x in (tx0,(tx0+tx1)//2,tx1) else v.set(x,1,tz2,pal['floor_alt']) if False else None
        # solid simple table: planks y1 + slab top y2
        for x in range(tx0,tx1+1):
            for tz2 in (tz,tz-1):
                v.set(x,1,tz2,pal['wood']); v.set(x,2,tz2,pal['wood_slab']+'[type=bottom]')
        # benches
        for tz2 in (tz+1,tz-2):
            for x in range(tx0,tx1+1):
                if (x in (tx0,tx1) or x==(tx0+tx1)//2): v.set(x,1,tz2,stair(pal['wood_stairs'],'south' if tz2>tz else 'north'))
    for (lx,lz) in ((-9,-13),(2,-13)): v.set(lx,3,lz,LNH)
    for (lx,lz) in ((-10,-8),(2,-8),(dx,-10)): v.set(lx,8,lz,LNH)
    # registration counter x -10..-7, z -8
    for x in range(-10,-6):
        v.set(x,1,-8,pal['wood']); v.set(x,2,-8,pal['wood_slab']+'[type=bottom]')
        if x in (-10,-7): v.set(x,2,-8,LN)
    for x in (-9,-8): v.set(x,1,-9,BARREL)
    # bookshelves along east wall x=5 z -17..-11 y1..2
    for z in range(-17,-10,2):
        v.set(5,1,z,'minecraft:bookshelf'); v.set(5,2,z,'minecraft:bookshelf')
        v.set(4,1,z,'minecraft:bookshelf') if z in (-17,-11) else None
    v.set(x1-1,1,z1-2,CHEST('south')) if False else None
    # south front hall decor: banners inside, chest near entry
    v.set(x1-1,1,-7,CHEST('north')); v.set(x0+1,1,-7,BARREL)
    for (lx,lz) in ((x0+2,z1-1),(x1-2,z1-1)): v.set(lx,6,lz,LNH)
    # tavern annex x 8..17, z -14..-5 (10x10)
    tx0,tz0=8,-14; tw=10; td=10; tx1,tz1=tx0+tw-1,tz0+td-1; twh=6
    for x in range(tx0,tx1+1):
        for z in range(tz0,tz1+1): v.set(x,0,z,pal['floor'])
    for x in range(tx0,tx1+1):
        for z in range(tz0,tz1+1):
            if not (x in (tx0,tx1) or z in (tz0,tz1)): continue
            corner=(x in (tx0,tx1) and z in (tz0,tz1))
            for y in range(1,twh+1):
                if corner or y in (3,twh): blk=pal['log']
                elif y<=2: blk=pal['wall_base'] if y==1 else pal['floor_alt']
                else: blk=pal['plaster'] if y>=4 else pal['wood']
                v.set(x,y,z,blk)
    # door on west wall (x=tx0) center z=-9
    lo,hi=door_pair(pal['door'],'west'); v.set(tx0,1,-9,lo); v.set(tx0,2,-9,hi)
    for x in range(tx0+2,tx1-1):
        if (x-tx0)%3==1: v.set(x,3,tz1,GLASS); v.set(x,4,tz1,GLASS); v.set(x,2,tz1,GLASS) if False else None
        if (x-tx0)%3==2: v.set(x,3,tz0,GLASS)
    for z in range(tz0+2,tz1-1):
        if (z-tz0)%3==1: v.set(tx1,3,z,GLASS); v.set(tx1,4,z,GLASS)
    # roof (along_x since w>=d) & chimney
    rx0,rz0,rx1,rz1=tx0, tz0, tx1, tz1
    rs=pal['roof_stairs']; rb=pal['roof_block']; k=0
    while True:
        zl=rz0-1+k; zh=rz1+1-k
        if zl>zh: break
        for x in range(rx0-1,rx1+2):
            if zl==zh: v.set(x,twh+1+k,zl,rb)
            else:
                v.set(x,twh+1+k,zl,stair(rs,'north')); v.set(x,twh+1+k,zh,stair(rs,'south'))
                for z in range(zl+1,zh): v.set(x,twh+1+k,z,rb)
        k+=1
    v.fill(tx1-1,1,tz0+1,tx1-1,twh+5,tz0+1,pal['wall']); v.set(tx1-1,twh+6,tz0+1,CAMP('north'))
    # tavern interior: bar along north wall, hearth, tables, barrels, chest
    for x in range(tx0+2,tx1-1): v.set(x,1,tz0+2,pal['wood']); v.set(x,2,tz0+2,pal['wood_slab']+'[type=bottom]')
    for x in (tx0+2,tx0+5): v.set(x,1,tz0+1,BARREL)
    v.set(tx0+1,1,tz1-2,CAMP('east')); v.set(tx0+4,1,tz1-3,pal['fence']); v.set(tx0+4,2,tz1-3,pal['wood_slab']+'[type=bottom]'); v.set(tx0+4,3,tz1-3,LN)
    v.set(tx1-2,1,tz1-2,CHEST('west')); v.set(tx0+1,1,tz0+1,BARREL)
    v.set(tx0+5,5,(tz0+tz1)//2,LNH); v.set(tx1-3,5,(tz0+tz1)//2,LNH)
    # front sign tavern
    v.sign(tx0-1,4,-7,pal['sign']+'[facing=west,waterlogged=false]',['Таверна','«Последний','приют»','']) if False else None
    # courtyard fountain 5x5 at (1,2): rim y1, water 3x3
    fx,fz=1,2
    for x in range(fx-2,fx+3):
        for z in range(fz-2,fz+3):
            if max(abs(x-fx),abs(z-fz))==2:
                v.set(x,1,z,pal['wall_accent'] if (x+z)%2==0 else pal['wall'])
                v.set(x,0,z,pal['road_alt'])
            else:
                v.set(x,1,z,'minecraft:water[level=0]'); v.set(x,0,z,pal['road_alt'])
    v.set(fx,2,fz,pal['wall']); v.set(fx,3,fz,pal['wall_accent']); v.set(fx,4,fz,'minecraft:stone_brick_slab[type=bottom]')
    # training yard SE x 8..18? wall inner 18; use x 8..17, z 0..10 (fenced, opening toward courtyard west z 4..6)
    for x in range(8,18):
        if not (4<=x<=6): v.set(x,1,0,pal['fence']) if False else None
        v.set(x,0,0,'minecraft:coarse_dirt')
    for z in range(0,11):
        for x in range(8,18): v.set(x,0,z,'minecraft:coarse_dirt' if (x+z)%3 else 'minecraft:dirt_path')
    for x in range(8,18):
        v.set(x,1,10,pal['fence'])
        if not (4<=z<=6): pass
    for z in range(0,11):
        v.set(8,1,z,pal['fence']) if not (4<=z<=6) else None
        v.set(17,1,z,pal['fence']) if not (4<=z<=6) else None
    v.set(8,0,4,pal['road_alt']); v.set(8,0,5,pal['road_alt']); v.set(8,0,6,pal['road_alt'])
    for (hx,hz) in ((12,7),(13,7),(15,3)):
        v.set(hx,1,hz,pal['fence']); v.set(hx,2,hz,HAY); v.set(hx,3,hz,HAY)
    for x in range(11,15): v.set(x,1,9,pal['fence']); v.set(x,2,9,'minecraft:iron_bars')
    v.set(10,1,8,'minecraft:anvil[facing=north]'); v.set(11,1,8,'minecraft:grindstone[face=floor,facing=north]')
    v.set(16,1,8,CHEST('west')); v.set(15,1,8,'minecraft:crafting_table'); v.set(15,1,9,BARREL)
    v.set(13,1,4,CAMP('north'))
    # lamp posts courtyard
    for (lx,lz) in ((-10,6),(5,7),(-10,-4),(6,-3),(12,12),(-15,2)):
        if not (v.b.get((lx,1,lz))): lamp(v,lx,lz,3)
    # gardens/trees inside and outside
    for (tx,tz) in ((-15,-10),(-15,4),(15,12),(-26,-24),(24,-24),(-26,22),(24,22),(-26,6),(25,4)):
        v.set(tx,0,tz,GRASS) if False else None
        tree(v,tx,tz,2,4)
    return v

def main():
    # wipe old city generator outputs
    for d in ('hub','cap_ardenwald','cap_solvein','cap_liria','outpost_north'):
        p=os.path.join(DIR_ST,d)
        if os.path.isdir(p): shutil.rmtree(p)
    for d in ('ardenwald','solvein','liria','north','hub'):
        p=os.path.join(DIR_FN,'build',d)
        if os.path.isdir(p): shutil.rmtree(p)
    v=hub()
    tiles,stats=g.write_city_templates('hub',v,-32,-32,2,2)
    lines=[]
    for b in fill_boxes(32,-8,-1,32,chunk=32,ystep=8): lines.append('fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:stone'%b)
    for b in fill_boxes(32,0,23,32,chunk=32,ystep=24): lines.append('fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:air'%b)
    for tn,dx,dz,dy in tiles: lines.append(f'place template darkrpg:{tn} ~{dx} ~{dy} ~{dz}')
    lines += ['# waystone obelisk','waystones place ~-9 ~1 ~-3 waystone Последний очаг']
    fn('build/hub/place_now',lines)
    fn('build/hub/start',['scoreboard players set #built_hub darkrpg.state 1','forceload add -40 -40 40 40','schedule function darkrpg:build/hub/position 20t'])
    fn('build/hub/position',['execute unless loaded 0 0 0 run schedule function darkrpg:build/hub/position 20t','execute if loaded 0 0 0 run function darkrpg:build/hub/spawn'])
    fn('build/hub/spawn',['execute unless entity @e[tag=darkrpg_site_hub,limit=1] run summon marker 0 0 0 {Tags:["darkrpg_site","darkrpg_site_hub"]}',
        'execute store result entity @e[tag=darkrpg_site_hub,limit=1] Pos[1] double 1 run scoreboard players get #base_y darkrpg.state',
        'execute unless entity @e[tag=darkrpg_probe_hub,limit=1] run summon armor_stand 0 250 0 {Tags:["darkrpg_probe_hub"],NoGravity:0b,Invulnerable:1b,Invisible:1b}',
        'schedule function darkrpg:build/hub/probe 100t'])
    fn('build/hub/probe',['execute unless entity @e[tag=darkrpg_probe_hub,limit=1] run schedule function darkrpg:build/hub/probe 20t',
        'execute if entity @e[tag=darkrpg_probe_hub,limit=1] store result entity @e[tag=darkrpg_site_hub,limit=1] Pos[1] double 1 run data get entity @e[tag=darkrpg_probe_hub,limit=1] Pos[1]',
        'execute unless entity @e[tag=darkrpg_probe_hub,limit=1] run schedule function darkrpg:build/hub/probe 20t',
        'execute if entity @e[tag=darkrpg_probe_hub,limit=1] run kill @e[tag=darkrpg_probe_hub]',
        'execute if entity @e[tag=darkrpg_site_hub,limit=1] run schedule function darkrpg:build/hub/place 5t'])
    fn('build/hub/place',['execute at @e[tag=darkrpg_site_hub,limit=1] run function darkrpg:build/hub/place_now','schedule function darkrpg:build/hub/finish 10t'])
    fn('build/hub/finish',['forceload remove -40 -40 40 40','function darkrpg:build/hub/welcome'])
    # welcome & greeting remain (same spawn offsets)
    # load / tick / debug rewrite
    load=['scoreboard objectives add darkrpg.state dummy',
          'scoreboard objectives add darkrpg.season dummy','scoreboard objectives add darkrpg.cold dummy',
          'scoreboard players set #one darkrpg.state 1','scoreboard players set #two darkrpg.state 2','scoreboard players set #three darkrpg.state 3','scoreboard players set #five darkrpg.state 5','scoreboard players set #eight darkrpg.state 8','scoreboard players set #twelve darkrpg.state 12',
          'execute unless score #base_y darkrpg.state matches -2147483648..2147483647 run scoreboard players set #base_y darkrpg.state -1',
          'execute unless score #init_done darkrpg.state matches -2147483648..2147483647 run scoreboard players set #init_done darkrpg.state 0',
          'execute unless score #built_hub darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_hub darkrpg.state 0',
          'scoreboard players set #timer darkrpg.state 0','scoreboard players set #parity darkrpg.state 0',
          'worldborder center 0 0','worldborder set 10000','worldborder warning distance 25','worldborder damage buffer 8','worldborder damage amount 0.4']
    fn('load',load)
    tick=['execute as @a[tag=!darkrpg.joined] run function darkrpg:player/first_join','# 8.5 timer','scoreboard players add #timer darkrpg.state 1','execute if score #timer darkrpg.state matches 20.. run function darkrpg:systems/second']
    fn('tick',tick)
    fn('debug/reset_sites',['scoreboard players set #built_hub darkrpg.state 0','kill @e[type=minecraft:marker,tag=darkrpg_site]','kill @e[tag=darkrpg_probe_hub]','tellraw @s [{"text":"[DarkRPG] ","color":"gold"},{"text":"Флаг хаба сброшен. /function darkrpg:build/hub/start","color":"gray"}]'])
    print('hub compact:', len(v.b),'blocks', len(tiles),'tiles', sum(s[3] for s in stats),'bytes')
main()
