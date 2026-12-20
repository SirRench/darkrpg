# -*- coding: utf-8 -*-
import os, sys, json, shutil, importlib.util
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
TMP=os.path.join(os.environ['TEMP'],'mc-darkrpg-check')
spec=importlib.util.spec_from_file_location('g', os.path.join(TMP,'gen_8_1_world.py')); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
Vox=g.Vox; stair=g.stair; door_pair=g.door_pair; fn=g.fn; fill_boxes=g.fill_boxes
LN='minecraft:lantern[hanging=false,waterlogged=false]'; LNH='minecraft:lantern[hanging=true,waterlogged=false]'
CAMP=lambda f='north': f'minecraft:campfire[facing={f},lit=true,signal_fire=false,waterlogged=false]'
CHEST=lambda f='north': f'minecraft:chest[facing={f},type=single,waterlogged=false]'
BARREL='minecraft:barrel[facing=up,open=false]'; HAY='minecraft:hay_block[axis=y]'; GLASS='minecraft:glass_pane'
GRASS='minecraft:grass_block[snowy=false]'

def mkpal(base, **kw):
    p=dict(g.PAL[base]); p.update(kw); return p
PL={
 'ardenwald': mkpal('ardenwald', plaster='minecraft:calcite', wall='minecraft:stone_bricks', wall_base='minecraft:cobbled_deepslate', wall_accent='minecraft:polished_deepslate', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:stone_bricks', roof_stairs='minecraft:deepslate_tile_stairs', roof_block='minecraft:deepslate_tiles', ground_in='minecraft:cobblestone', ground_alt='minecraft:mossy_cobblestone', road='minecraft:stone_bricks', road_alt='minecraft:polished_andesite', accent='minecraft:blue_wool', accent2='minecraft:white_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:spruce_planks', log='minecraft:spruce_log[axis=y]', wood_stairs='minecraft:spruce_stairs', door='minecraft:spruce_door', fence='minecraft:spruce_fence', sign='minecraft:spruce_wall_sign', floor='minecraft:spruce_planks', floor_alt='minecraft:stone_bricks', tree_log='minecraft:spruce_log[axis=y]', tree_leaves='minecraft:spruce_leaves[persistent=true]'),
 'solvein': mkpal('solvein', plaster='minecraft:smooth_sandstone', wall='minecraft:sandstone', wall_base='minecraft:smooth_sandstone', wall_accent='minecraft:cut_sandstone', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:cut_sandstone', roof_stairs='minecraft:brick_stairs', roof_block='minecraft:bricks', ground_in='minecraft:sandstone', ground_alt='minecraft:smooth_sandstone', road='minecraft:smooth_sandstone', road_alt='minecraft:cut_sandstone', accent='minecraft:red_wool', accent2='minecraft:white_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:acacia_planks', log='minecraft:acacia_log[axis=y]', wood_stairs='minecraft:acacia_stairs', door='minecraft:acacia_door', fence='minecraft:acacia_fence', sign='minecraft:acacia_wall_sign', floor='minecraft:acacia_planks', floor_alt='minecraft:smooth_sandstone', tree_log='minecraft:acacia_log[axis=y]', tree_leaves='minecraft:acacia_leaves[persistent=true]'),
 'liria': mkpal('liria', plaster='minecraft:calcite', wall='minecraft:stone_bricks', wall_base='minecraft:cobblestone', wall_accent='minecraft:mossy_stone_bricks', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:stone_bricks', roof_stairs='minecraft:brick_stairs', roof_block='minecraft:bricks', ground_in='minecraft:cobblestone', ground_alt='minecraft:mossy_cobblestone', road='minecraft:stone_bricks', road_alt='minecraft:mossy_stone_bricks', accent='minecraft:green_wool', accent2='minecraft:white_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:oak_planks', log='minecraft:oak_log[axis=y]', wood_stairs='minecraft:oak_stairs', door='minecraft:oak_door', fence='minecraft:oak_fence', sign='minecraft:oak_wall_sign', floor='minecraft:oak_planks', floor_alt='minecraft:mossy_stone_bricks', tree_log='minecraft:oak_log[axis=y]', tree_leaves='minecraft:oak_leaves[persistent=true]'),
 'hub': mkpal('ardenwald', plaster='minecraft:calcite', wall='minecraft:stone_bricks', wall_base='minecraft:cobblestone', wall_accent='minecraft:mossy_stone_bricks', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:stone_bricks', roof_stairs='minecraft:deepslate_tile_stairs', roof_block='minecraft:deepslate_tiles', ground_in='minecraft:cobblestone', ground_alt='minecraft:mossy_cobblestone', road='minecraft:dirt_path', road_alt='minecraft:stone_bricks', accent='minecraft:blue_wool', accent2='minecraft:white_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:spruce_planks', log='minecraft:spruce_log[axis=y]', wood_stairs='minecraft:spruce_stairs', door='minecraft:spruce_door', fence='minecraft:spruce_fence', sign='minecraft:spruce_wall_sign', floor='minecraft:spruce_planks', floor_alt='minecraft:stone_bricks', tree_log='minecraft:spruce_log[axis=y]', tree_leaves='minecraft:spruce_leaves[persistent=true]'),
 'north': mkpal('north', plaster='minecraft:spruce_planks', wall='minecraft:cobblestone', wall_base='minecraft:mossy_cobblestone', wall_accent='minecraft:stone_bricks', wall_cracked='minecraft:cracked_stone_bricks', tower='minecraft:cobblestone', roof_stairs='minecraft:spruce_stairs', roof_block='minecraft:spruce_planks', ground_in='minecraft:coarse_dirt', ground_alt='minecraft:dirt_path', road='minecraft:dirt_path', road_alt='minecraft:cobblestone', accent='minecraft:gray_wool', accent2='minecraft:light_gray_wool', accent_gold='minecraft:yellow_wool', wood='minecraft:spruce_planks', log='minecraft:spruce_log[axis=y]', wood_stairs='minecraft:spruce_stairs', door='minecraft:spruce_door', fence='minecraft:spruce_fence', sign='minecraft:spruce_wall_sign', floor='minecraft:spruce_planks', floor_alt='minecraft:cobblestone', tree_log='minecraft:spruce_log[axis=y]', tree_leaves='minecraft:spruce_leaves[persistent=true]'),
}

def roof(v,x0,x1,z0,z1,y0,pal,along_x=True):
    rs=pal['roof_stairs']; rb=pal['roof_block']; k=0
    while True:
        if along_x:
            zl=z0+k; zh=z1-k
            if zl>zh: break
            for x in range(x0,x1+1):
                if zl==zh: v.set(x,y0+k,zl,rb)
                else:
                    v.set(x,y0+k,zl,stair(rs,'north')); v.set(x,y0+k,zh,stair(rs,'south'))
                    for z in range(zl+1,zh): v.set(x,y0+k,z,rb)
        else:
            xl=x0+k; xh=x1-k
            if xl>xh: break
            for z in range(z0,z1+1):
                if xl==xh: v.set(xl,y0+k,z,rb)
                else:
                    v.set(xl,y0+k,z,stair(rs,'west')); v.set(xh,y0+k,z,stair(rs,'east'))
                    for x in range(xl+1,xh): v.set(x,y0+k,z,rb)
        k+=1
    return y0+k

def pyr(v,x0,z0,x1,z1,y0,pal):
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

def spire(v,x0,z0,x1,z1,y0,y1,pal,rh=4):
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            for y in range(y0,y1+1):
                blk=pal['wall_base'] if y<=y0+1 else (pal['wall_accent'] if y==y1-2 and (x in (x0,x1) or z in (z0,z1)) else pal['tower'])
                v.set(x,y,z,blk)
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if (x in (x0,x1) or z in (z0,z1)) and (x+z)%2==0: v.set(x,y1+1,z,pal['wall_accent'])
    top=pyr(v,x0,z0,x1,z1,y1+1,pal)
    cx,cz=(x0+x1)//2,(z0+z1)//2
    v.set(cx,top,cz,pal['fence']); v.set(cx,top+1,cz,LN)

def lamp(v,x,z,pal,h=3):
    for y in range(1,h): v.set(x,y,z,pal['fence'])
    v.set(x,h,z,LN)

def tree_spot(v,x,z,pal,r=2,h=5):
    for dx in range(-r,r+1):
        for dz in range(-r,r+1):
            if abs(dx)+abs(dz)<=r+1: v.set(x+dx,0,z+dz,GRASS)
    g.tree(v,x,z,pal,y0=1,h=h)

def house(v,x0,z0,w,d,side,pal,floors=1,chimney=True):
    x1,z1=x0+w-1,z0+d-1; wh=5 if floors==1 else 8
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): v.set(x,0,z,pal['floor'])
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if not (x in (x0,x1) or z in (z0,z1)): continue
            corner=(x in (x0,x1) and z in (z0,z1))
            for y in range(1,wh+1):
                if corner or y in (3,wh): blk=pal['log']
                elif y<=2: blk=pal['wall'] if y==1 else pal['floor_alt']
                else: blk=pal['wood'] if (floors==2 and y==5) else pal['plaster']
                v.set(x,y,z,blk)
    sides={'north':[(x,z0) for x in range(x0,x1+1)],'south':[(x,z1) for x in range(x0,x1+1)],'west':[(x0,z) for z in range(z0,z1+1)],'east':[(x1,z) for z in range(z0,z1+1)]}
    dp={'north':(x0+w//2,z0),'south':(x0+w//2,z1),'west':(x0,z0+d//2),'east':(x1,z0+d//2)}[side]
    for sd,cells in sides.items():
        for i,(x,z) in enumerate(cells):
            if x in (x0,x1) and z in (z0,z1): continue
            if (x,z)==dp:
                lo,hi=door_pair(pal['door'],sd); v.set(x,1,z,lo); v.set(x,2,z,hi); continue
            if i%3==2 and 0<i<len(cells)-1:
                v.set(x,3,z,GLASS)
                if wh>=7:
                    v.set(x,6,z,GLASS)
                    if i%6==2: v.set(x,4,z,GLASS)
            elif floors==2 and sd in ('north','south') and i%3==0 and 0<i<len(cells)-1 and wh>=7:
                v.set(x,6,z,GLASS)
    dx,dz=dp
    if side=='south': v.set(dx+2,1,z1+1,LN)
    elif side=='north': v.set(dx+2,1,z0-1,LN)
    elif side=='west': v.set(x0-1,1,dz+2,LN)
    else: v.set(x1+1,1,dz+2,LN)
    v.set((x0+x1)//2,wh,(z0+z1)//2,LNH)
    v.set(x0+1,1,z1-1,CHEST('north'))
    if chimney:
        cx,cz=x0+1,z0+1; rh=max(0,(min(w,d)+1)//2)
        v.fill(cx,1,cz,cx,wh+rh+1,cz,pal['wall']); v.set(cx,wh+rh+2,cz,CAMP('north'))
    roof(v,x0-1,x1+1,z0-1,z1+1,wh+1,pal,along_x=(w>=d))

def tavern(v,x0,z0,w,d,pal,sign_lines=None):
    x1,z1=x0+w-1,z0+d-1; wh=8
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): v.set(x,0,z,pal['floor'])
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if not (x in (x0,x1) or z in (z0,z1)): continue
            corner=(x in (x0,x1) and z in (z0,z1))
            for y in range(1,wh+1):
                if corner or y in (3,5,wh): blk=pal['log']
                elif y<=2: blk=pal['wall_base'] if y==1 else pal['floor_alt']
                else: blk=pal['plaster'] if y>=6 else pal['wood']
                v.set(x,y,z,blk)
    dx=x0+w//2
    lo,hi=door_pair(pal['door'],'south'); v.set(dx,1,z1,lo); v.set(dx,2,z1,hi)
    for x in range(x0+2,x1-1):
        if abs(x-dx)<=2: continue
        if (x-x0)%3==1: v.set(x,3,z1,GLASS); v.set(x,4,z1,GLASS)
        if (x-x0)%4==1: v.set(x,6,z1,GLASS); v.set(x,7,z1,GLASS)
    for z in range(z0+2,z1-1):
        if (z-z0)%3==1: v.set(x1,3,z,GLASS); v.set(x1,4,z,GLASS); v.set(x0,3,z,GLASS); v.set(x0,4,z,GLASS)
        if (z-z0)%4==2: v.set(x1,6,z,GLASS); v.set(x0,6,z,GLASS)
    for x in range(x0+2,x1-1):
        if abs(x-dx)<=1: continue
        if (x-x0)%4==2: v.set(x,3,z0,GLASS); v.set(x,6,z0,GLASS)
    for xx in (dx-3,dx+3):
        v.set(xx,1,z1+2,pal['fence']); v.set(xx,2,z1+2,pal['fence'])
    for x in range(dx-4,dx+5):
        if abs(x-dx)>1: v.set(x,1,z1+1,stair(pal['wood_stairs'],'south'))
    if sign_lines:
        v.sign(dx+2,4,z1+1,pal['sign']+'[facing=south,waterlogged=false]',sign_lines)
    cx,cz=x0+2,z0+2
    v.fill(cx,1,cz,cx,wh+6,cz,pal['wall']); v.set(cx,wh+7,cz,CAMP('north'))
    roof(v,x0-1,x1+1,z0-1,z1+1,wh+1,pal,along_x=(w>=d))
    for x in range(x0+3,x1-2):
        if x!=dx: v.set(x,1,z0+3,pal['wood_slab']+'[type=bottom]')
    for x in (x0+4,x0+7,x0+10,x0+13,x0+16):
        if x<x1: v.set(x,1,z0+2,BARREL)
    v.set(x0+3,1,z0+d-4,CAMP('south'))
    for (tx,tz) in ((x0+8,z0+7),(x0+12,z0+7),(x0+10,z0+10),(x0+15,z0+11)):
        if x0+2<=tx<=x1-2 and z0+2<=tz<=z1-2:
            v.set(tx,1,tz,pal['fence']); v.set(tx,2,tz,pal['wood_slab']+'[type=bottom]'); v.set(tx,3,tz,LN)
    for (lx,lz) in ((x0+5,z0+5),(x1-5,z0+5),(x0+5,z1-5),(x1-5,z1-5)): v.set(lx,wh,lz,LNH)
    v.set(x0+2,1,z0+2,CHEST('south')); v.set(x1-2,1,z0+2,CHEST('south'))
    v.set(x1+1,1,z0+3,BARREL); v.set(x1+1,1,z0+4,BARREL)

def forge(v,x0,z0,w,d,pal):
    x1,z1=x0+w-1,z0+d-1; wh=6
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): v.set(x,0,z,pal['floor_alt'])
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if not (x in (x0,x1) or z in (z0,z1)): continue
            corner=(x in (x0,x1) and z in (z0,z1))
            for y in range(1,wh+1):
                if corner or y==wh: blk=pal['log']
                elif y<=2: blk=pal['wall_base'] if y==1 else pal['wall_accent']
                else: blk=pal['wall']
                v.set(x,y,z,blk)
    dz=z0+d//2
    lo,hi=door_pair(pal['door'],'west'); v.set(x0,1,dz,lo); v.set(x0,2,dz,hi)
    for x in range(x0+2,x1-1,3): v.set(x,3,z1,GLASS); v.set(x,3,z0,GLASS)
    cx,cz=x1-2,z0+2
    v.fill(cx,1,cz,cx+1,wh+7,cz,pal['wall']); v.set(cx,wh+8,cz,CAMP('north'))
    roof(v,x0-1,x1+1,z0-1,z1+1,wh+1,pal,along_x=(w>=d))
    fx=x1-1
    for i,z in enumerate(range(z0+4,z1-2,2)):
        blk='minecraft:blast_furnace[facing=west,lit=true]' if i==0 else ('minecraft:smoker[facing=west,lit=true]' if i==1 else 'minecraft:furnace[facing=west,lit=true]')
        v.set(fx,1,z,blk)
    v.set(x0+3,1,z0+3,'minecraft:anvil[facing=north]'); v.set(x0+5,1,z0+3,'minecraft:stonecutter[facing=north]'); v.set(x0+7,1,z0+3,'minecraft:grindstone[face=floor,facing=north]')
    v.set(x0+2,1,z1-2,CHEST('north')); v.set(x0+3,1,z1-2,BARREL); v.set(x0+2,1,z0+d//2+2,'minecraft:water_cauldron[level=3]')
    v.set((x0+x1)//2,wh,(z0+z1)//2,LNH); v.set(x0-1,1,z1-1,BARREL); v.set(x0-2,1,z1-2,HAY)

def stables(v,x0,z0,w,d,pal,paddock=False):
    x1,z1=x0+w-1,z0+d-1
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): v.set(x,0,z,'minecraft:dirt_path' if (x+z)%3 else 'minecraft:coarse_dirt')
    for x in range(x0,x1+1,4):
        for z in (z0,z1):
            for y in range(1,5): v.set(x,y,z,pal['log'])
    for z in range(z0+2,z1,4):
        for x in (x0,x1):
            for y in range(1,5): v.set(x,y,z,pal['log'])
    for x in range(x0-1,x1+2):
        for z in range(z0-1,z1+2): v.set(x,5,z,pal['roof_block'])
    for x in range(x0-1,x1+2):
        v.set(x,6,z0-1,stair(pal['roof_stairs'],'north')); v.set(x,6,z1+1,stair(pal['roof_stairs'],'south'))
    zm=z0+d//2
    for x in range(x0+1,x1):
        if (x-x0)%4: v.set(x,1,zm,pal['fence'])
    for (hx,hz) in ((x0+2,z1-2),(x0+3,z1-2),(x1-2,z1-2),(x1-3,z1-2)):
        v.set(hx,1,hz,HAY); v.set(hx,2,hz,HAY)
    v.set(x0+6,1,z0+1,BARREL); v.set(x0+7,1,z0+1,BARREL); v.set(x0+9,1,z1-1,'minecraft:water_cauldron[level=3]')
    v.set((x0+x1)//2,4,(z0+z1)//2,LNH)
    if paddock:
        pz0,pz1=z1+2,z1+8
        for x in range(x0,x1+1):
            v.set(x,1,pz0,pal['fence']); v.set(x,1,pz1,pal['fence'])
        for z in range(pz0,pz1+1):
            v.set(x0,1,z,pal['fence']); v.set(x1,1,z,pal['fence'])
        v.set(x0+3,1,pz1,None); v.set(x0+4,1,pz1,None)
        for (hx,hz) in ((x0+2,pz0+3),(x0+3,pz0+3),(x1-2,pz1-2)):
            v.set(hx,1,hz,HAY); v.set(hx,2,hz,HAY)

def fountain(v,pal,cx=0,cz=0):
    for x in range(cx-4,cx+5):
        for z in range(cz-4,cz+5):
            d=max(abs(x-cx),abs(z-cz))
            if d==4: v.set(x,1,z,pal['wall_accent'] if (x+z)%2==0 else pal['wall'])
            elif d<=3: v.set(x,1,z,'minecraft:water[level=0]')
            v.set(x,0,z,pal['road_alt'])
    for dx in (-1,0,1):
        for dz in (-1,0,1): v.set(cx+dx,1,cz+dz,pal['wall_accent']); v.set(cx+dx,2,cz+dz,pal['wall'])
    v.fill(cx,3,cz,cx,5,cz,pal['wall_accent']); v.set(cx,6,cz,LN)
    for (dx,dz) in ((-4,-4),(4,-4),(-4,4),(4,4)): v.set(cx+dx,2,cz+dz,LN)

def stall(v,cx,cz,pal):
    for dx in (-2,2):
        for dz in (-1,2):
            for y in (1,2): v.set(cx+dx,y,cz+dz,pal['fence'])
    for dx in range(-2,3):
        v.set(cx+dx,1,cz+2,pal['wood']); v.set(cx+dx,2,cz-1,pal['wood_slab']+'[type=bottom]')
        for dz in range(-2,2):
            blk=pal['accent'] if (dx+dz)%2==0 else pal['accent2']
            if dx in (-2,2): v.set(cx+dx,3,cz+dz,stair(pal['roof_stairs'],'west' if dx==-2 else 'east'))
            else: v.set(cx+dx,3,cz+dz,blk)
    v.set(cx,2,cz+2,HAY); v.set(cx+1,2,cz+2,BARREL); v.set(cx-1,1,cz,LN)

def exit_sign(v,x,z,pal,lines,facing):
    for y in (1,2,3): v.set(x,y,z,pal['wall'])
    dx,dz={'north':(0,-1),'south':(0,1),'east':(1,0),'west':(-1,0)}[facing]
    v.set(x,4,z,pal['fence']); v.set(x,5,z,LN)
    v.sign(x+dx,3,z+dz,pal['sign']+f'[facing={facing},waterlogged=false]',lines)

def exits(v,pal,half,west,east,north,south):
    # roads from half..63 along axes (capital centered at 0,0)
    for x in list(range(half,64))+list(range(-63,-half+1)):
        for dz in range(-2,3): v.set(x,0,dz,pal['road'] if (x+dz)%4 else 'minecraft:gravel')
    for z in list(range(half,64))+list(range(-63,-half+1)):
        for dx in range(-2,3): v.set(dx,0,z,pal['road'] if (z+dx)%4 else 'minecraft:gravel')
    exit_sign(v,-60,5,pal,west,'south'); exit_sign(v,60,5,pal,east,'south')
    exit_sign(v,5,-60,pal,north,'east'); exit_sign(v,5,60,pal,south,'east')

def keep(v,pal):
    x0,z0,x1,z1=-45,-45,-17,-17
    for x in range(x0+2,x1-1):
        for z in range(z0+2,z1-1):
            blk=pal['road_alt'] if ((x+z)%9==0 and -31<=z<=-19) else (pal['road_alt'] if (x+z)%7==0 else (pal['ground_in'] if (x*7+z*3)%5 else pal['ground_alt']))
            v.set(x,0,z,blk)
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            e=min(x-x0,x1-x,z-z0,z1-z)
            if e<=1:
                for y in range(1,11):
                    v.set(x,y,z,pal['wall_base'] if y<=2 else (pal['wall_accent'] if y==7 and e==0 else pal['wall']))
                if e==0 and (x+z)%2==0: v.set(x,11,z,pal['wall_accent'])
    for (tx,tz) in ((x0,z0),(x1-6,z0),(x0,z1-6),(x1-6,z1-6)): spire(v,tx,tz,tx+6,tz+6,1,14,pal,5)
    gx=-31
    for dx in range(-1,2):
        for y in range(1,5): v.set(gx+dx,y,z1,None); v.set(gx+dx,y,z1-1,None)
    for dx in range(-2,3):
        for y in (5,7): v.set(gx+dx,y,z1,pal['wall_accent']); v.set(gx+dx,y,z1-1,pal['wall_accent'])
    for (tx,tz) in ((gx-7,z1-4),(gx+3,z1-4)): spire(v,tx,tz,tx+4,tz+4,1,12,pal,3)
    v.set(gx-3,2,z1+1,LN); v.set(gx+3,2,z1+1,LN)
    dx0,dx1,dz0,dz1=-37,-25,-41,-30
    for x in range(dx0,dx1+1):
        for z in range(dz0,dz1+1):
            for y in range(1,18): v.set(x,y,z,pal['wall_base'] if y<=2 else (pal['wall_accent'] if y==17 else pal['tower']))
    for x in range(dx0+2,dx1-1):
        for z in range(dz0+2,dz1-1):
            for y in range(1,6): v.set(x,y,z,None)
            v.set(x,0,z,pal['floor_alt'])
    gx2=(dx0+dx1)//2
    for dx in range(-1,2):
        for y in range(1,5): v.set(gx2+dx,y,dz1,None)
    for dx in range(-2,3): v.set(gx2+dx,6,dz1,pal['wall_accent'])
    for x in (dx0+3,dx1-3):
        for y in (8,12): v.set(x,y,dz1,GLASS)
    for bx in (gx2-4,gx2+4):
        for y in (8,9,10,11): v.set(bx,y,dz1,pal['accent'])
        v.set(bx,10,dz1,pal['accent_gold'])
    for (tx,tz) in ((dx0,dz0),(dx1-3,dz0),(dx0,dz1-3),(dx1-3,dz1-3)): spire(v,tx,tz,tx+3,tz+3,1,20,pal,3)
    top=pyr(v,dx0,dz0,dx1,dz1,18,pal); v.set(gx2,top,(dz0+dz1)//2,LN)
    for (lx,lz) in ((x0+5,z0+9),(x1-6,z0+9),(x0+5,z1-7)):
        lamp(v,lx,lz,pal,3)
    v.set(x0+4,1,z1-8,CHEST('south')); v.set(x0+4,1,z1-9,CHEST('south'))
    for (hx,hz) in ((x1-8,z1-8),(x1-7,z1-8),(x0+5,z0+5)):
        v.set(hx,1,hz,HAY); v.set(hx,2,hz,HAY)
    # courtyard tree/garden
    tree_spot(v,x1-5,z0+6,pal,2,4)

def capital(site,seed=1):
    pal=PL[site]; v=Vox()
    for x in range(-64,64):
        for z in range(-64,64):
            m=max(abs(x),abs(z))
            if m<=3 or (abs(x)<=12 and abs(z)<=12):
                blk=pal['road_alt'] if ((x*7+z*13+seed)%9==0 or abs(x) in (3,12) or abs(z) in (3,12)) else pal['road']
            elif m<=48:
                h=((x*73856093)^(z*19349663)^seed); sel=h%10
                blk=pal['ground_in'] if sel<4 else (pal['ground_alt'] if sel<6 else ('minecraft:dirt_path' if sel<8 else (pal['wall_cracked'] if sel==8 else 'minecraft:gravel')))
            elif m<=51: blk=pal['wall_base']
            else: blk=GRASS
            v.set(x,0,z,blk)
    city_lines=['Ордхейм','Арденвальд'] if site=='ardenwald' else (['Морнвейл','Сольвейн'] if site=='solvein' else ['Бриархольм','Лирия'])
    own=['Ордхейм','Королевство','Арденвальд',''] if site=='ardenwald' else (['Морнвейл','Республика','Сольвейн',''] if site=='solvein' else ['Бриархольм','Княжество','Лирия',''])
    hub_lines=['Хаб «Очаг» 2200','Ордхейм 4400','Морнвейл 4400','Бриархольм 3100']
    if site=='ardenwald':
        exits(v,pal,52,own,hub_lines,own,own)
    elif site=='solvein':
        exits(v,pal,52,hub_lines,own,own,own)
    else:
        exits(v,pal,52,own,own,hub_lines,own)
    for x in range(-51,52):
        for z in range(-51,52):
            m=max(abs(x),abs(z))
            if 49<=m<=51:
                for y in range(1,11):
                    blk=pal['wall_base'] if y<=2 else (pal['wall_accent'] if y==7 and m==50 else (pal['wall_cracked'] if (x*3+z*5+y)%17==0 else pal['wall']))
                    v.set(x,y,z,blk)
                if m==51 and (x+z)%2==0: v.set(x,11,z,pal['wall_accent'])
    for c in range(-48,49,8):
        if abs(c)<=5: continue
        for y in range(1,8):
            blk=pal['wall_base'] if y<=2 else pal['wall']
            for (bx,bz) in ((c,-52),(c,52),(-52,c),(52,c)): v.set(bx,y,bz,blk)
        for (bx,bz) in ((c,-52),(c,52),(-52,c),(52,c)): v.set(bx,8,bz,pal['wall_accent'])
    for c in range(-3,4):
        for t in range(49,52):
            for y in range(1,9):
                for (bx,bz) in ((c,-t),(c,t),(-t,c),(t,c)): v.set(bx,y,bz,None)
    for c in range(-4,5):
        for y in (9,10,11):
            for t in (51,50):
                for (bx,bz) in ((c,-t),(c,t),(-t,c),(t,c)): v.set(bx,y,bz,pal['wall_accent'] if y!=10 else pal['wall'])
    for (x0r,z0r) in ((-51,-51),(-51,42),(42,-51),(42,42)): spire(v,x0r,z0r,x0r+9,z0r+9,1,15,pal,5)
    for (c0,c1) in ((5,11),(-11,-5)):
        for (bx,bz) in ((c0,-51),(c1,-51),(c0,42),(c1,42),(-51,c0),(-51,c1),(42,c0),(42,c1)):
            spire(v,bx,bz,bx+6,bz+6,1,12,pal,4)
    keep(v,pal)
    tavern(v,6,-19,20,14,pal,['Таверна','«Пьяный','грифон»',''])
    forge(v,6,6,12,11,pal)
    stables(v,28,6,17,12,pal,False)
    res={(1,-1):[(6,6,25,19)],(1,1):[(6,6,17,16),(28,6,44,17),(21,6,27,17)],(-1,-1):[(4,4,46,46)]}
    def ov(a,b): return not (a[2]<b[0] or a[0]>b[2] or a[3]<b[1] or a[1]>b[3])
    slots=[(6,9),(17,10),(29,9)]
    for sx,sz in ((1,1),(-1,1),(1,-1),(-1,-1)):
        if (sx,sz)==(-1,-1): continue
        rows=[6,18,30] if (sx,sz)==(-1,1) else [21,33]
        for ri,zl in enumerate(rows):
            for ci,(xl,w) in enumerate(slots):
                r=(xl,zl,xl+w-1,zl+8)
                if any(ov(r,rr) for rr in res.get((sx,sz),[])): continue
                wx0=xl if sx>0 else -(xl+w-1); wz0=zl if sz>0 else -(zl+8)
                house(v,wx0,wz0,w,9,'north' if sz>0 else 'south',pal,floors=2 if (ri+ci+seed)%3==0 else 1,chimney=(ri+ci)%2==0)
    fountain(v,pal,0,0)
    for c in ((-8,-8),(8,-8),(-8,8),(8,8)): stall(v,c[0],c[1],pal)
    for lx,lz in ((-4,-4),(4,-4),(-4,4),(4,4),(-4,-24),(4,-24),(-4,24),(4,24),(-24,-4),(24,-4),(-24,4),(24,4),(-4,-38),(4,-38),(-4,38),(4,38),(-38,-4),(38,-4),(-38,4),(38,4),(5,-48),(-5,-48),(5,48),(-5,48),(-48,5),(-48,-5),(48,5),(48,-5)):
        lamp(v,lx,lz,pal,3)
    for tx,tz in ((40,38),(-42,38),(-8,42),(42,-30),(-42,40)):
        if abs(tx)<=44 and abs(tz)<=44: tree_spot(v,tx,tz,pal,2,4)
    for tx,tz in ((-60,-60),(-28,-60),(28,-60),(60,-60),(-60,-28),(60,-28),(-60,28),(60,28),(-60,60),(-28,60),(28,60),(60,60),(-60,0),(0,-60),(60,0),(0,60)):
        tree_spot(v,tx,tz,pal,2,4)
    return v

def hub():
    pal=PL['hub']; v=Vox()
    for x in range(-64,64):
        for z in range(-64,64):
            m=max(abs(x),abs(z))
            if m<=44:
                if abs(x+5)<=3 or abs(z-1)<=3: blk=pal['road_alt'] if ((x+z)%5) else pal['road']
                elif -21<=x<=9 and -17<=z<=7: blk=pal['road_alt'] if ((x*3+z)%7) else pal['ground_in']
                else:
                    sel=((x*31+z*17)^7)%10
                    blk='minecraft:dirt_path' if sel<4 else (pal['ground_in'] if sel<6 else (pal['ground_alt'] if sel<8 else 'minecraft:coarse_dirt'))
            elif m<=47: blk=pal['wall_base']
            else: blk=GRASS
            v.set(x,0,z,blk)
    for x in list(range(48,64))+list(range(-63,-47)):
        for dz in range(-2,3): v.set(x,0,1+dz,pal['road'] if (x+dz)%4 else 'minecraft:gravel')
    for z in list(range(48,64))+list(range(-63,-47)):
        for dx in range(-2,3): v.set(-5+dx,0,z,pal['road'] if (z+dx)%4 else 'minecraft:gravel')
    dir_lines=['← Ордхейм','Морнвейл →','↓ Бриархольм','↑ Чёрный Редут']
    exit_sign(v,-60,5,pal,dir_lines,'south'); exit_sign(v,60,5,pal,dir_lines,'south')
    exit_sign(v,-2,-60,pal,dir_lines,'east'); exit_sign(v,-2,60,pal,dir_lines,'east')
    for x in range(-47,48):
        for z in range(-47,48):
            m=max(abs(x),abs(z))
            if not (45<=m<=47): continue
            if -8<=x<=-2 and (z<=-45 or z>=45): continue
            if -3<=z<=5 and (x<=-45 or x>=45): continue
            h=((x*73856093)^(z*19349663)^5)&0xffffff; ht=1+h%4
            if h%8==0: ht=0
            if abs(x) in (46,47) and abs(z) in (46,47): ht=8
            for y in range(1,ht+1):
                sel=(x+z+y+(h>>3))%4
                v.set(x,y,z,pal['wall'] if sel==0 else (pal['wall_accent'] if sel==1 else (pal['wall_base'] if sel==2 else pal['wall_cracked'])))
    x0,z0,w,d=-21,-34,30,18; x1,z1=x0+w-1,z0+d-1; dx=x0+w//2
    house(v,x0,z0,w,d,'south',pal,floors=2,chimney=True)
    for bx in (dx-8,dx+8):
        for y in (4,5,6,7):
            v.set(bx,y,z1,pal['accent']); v.set(bx+1,y,z1,pal['accent'])
        v.set(bx,6,z1,pal['accent_gold']); v.set(bx+1,6,z1,pal['accent_gold'])
    v.set(dx,5,z1,pal['wood']); v.sign(dx,5,z1+1,pal['sign']+'[facing=south,waterlogged=false]',['Последний очаг','Гильдия','авантюристов',''])
    for z in range(z0+5,z1-4,2):
        v.set(x1-2,1,z,'minecraft:bookshelf'); v.set(x1-2,2,z,'minecraft:bookshelf')
    for tx in range(x0+5,x0+13):
        v.set(tx,1,z0+5,pal['fence']); v.set(tx,2,z0+5,pal['wood_slab']+'[type=bottom]')
        if tx%3==0: v.set(tx,3,z0+5,LN)
    for cx in range(dx-3,dx+2):
        v.set(cx,0,z0+3,pal['floor_alt']); v.set(cx,1,z0+3,CAMP('south')); v.set(cx,8,z0+3,pal['floor_alt'])
    tavern(v,14,-30,20,15,pal,['Таверна','«Последний','приют»',''])
    yx0,yx1,yz0,yz1=-40,-16,10,34
    for x in range(yx0,yx1+1):
        for z in range(yz0,yz1+1): v.set(x,0,z,'minecraft:coarse_dirt' if (x*3+z)%4 else 'minecraft:dirt_path')
    for x in range(yx0,yx1+1):
        if not (-30<=x<=-26): v.set(x,1,yz0,pal['fence']); v.set(x,1,yz1,pal['fence'])
    for z in range(yz0,yz1+1):
        if not (20<=z<=24): v.set(yx0,1,z,pal['fence']); v.set(yx1,1,z,pal['fence'])
    for tx,tz in ((-36,14),(-32,14),(-36,28),(-32,28),(-22,14),(-22,28)):
        v.set(tx,1,tz,pal['fence']); v.set(tx,2,tz,HAY); v.set(tx,3,tz,HAY)
    for x in range(-27,-19):
        v.set(x,1,32,pal['fence']); v.set(x,2,32,'minecraft:iron_bars')
    v.set(-18,1,31,'minecraft:anvil[facing=north]'); v.set(-19,1,31,'minecraft:grindstone[face=floor,facing=north]')
    v.set(-38,1,32,CHEST('east')); v.set(-37,1,32,'minecraft:crafting_table'); v.set(-36,1,32,BARREL)
    v.set(-28,1,29,CAMP('north')); v.set(-28,1,16,CAMP('north'))
    for lx,lz in ((-40,10),(-16,10),(-40,34),(-16,34)): lamp(v,lx,lz,pal,3)
    stables(v,15,12,19,15,pal,False)
    stall(v,38,-4,pal); stall(v,38,6,pal)
    fountain(v,pal,0,18)
    for lx,lz in ((5,-5),(-15,-5),(-15,7),(5,7),(-11,16),(-11,22),(11,12),(11,24)): lamp(v,lx,lz,pal,3)
    for tx,tz in ((-42,-40),(40,-42),(42,40),(-42,42),(-12,42),(44,20),(-44,-10)): tree_spot(v,tx,tz,pal,2,5)
    return v

def outpost():
    pal=PL['north']; v=Vox()
    for x in range(-32,32):
        for z in range(-32,32):
            m=max(abs(x),abs(z))
            if m<=22:
                sel=((x*31+z*17)^3)%10
                blk='minecraft:dirt_path' if sel<4 else ('minecraft:coarse_dirt' if sel<6 else (GRASS if sel<9 else 'minecraft:cobblestone'))
            elif m<=24: blk='minecraft:coarse_dirt'
            else: blk=GRASS
            v.set(x,0,z,blk)
    for z in range(25,32):
        for dx in range(-2,3): v.set(dx,0,z,pal['road'] if (z+dx)%4 else 'minecraft:gravel')
    exit_sign(v,4,29,pal,['Хаб 2000','Ордхейм 4400','Морнвейл 4400','Бриархольм 3100'],'south')
    for x in range(-24,25):
        for z in range(-24,25):
            m=max(abs(x),abs(z))
            if 23<=m<=24:
                if abs(x)<=2 and z>=23: continue
                for y in range(1,6):
                    v.set(x,y,z,'minecraft:stripped_dark_oak_log[axis=y]' if (x+z)%3 else 'minecraft:dark_oak_log[axis=y]')
                if (x*3+z)%2==0: v.set(x,6,z,pal['fence'])
    for tx,tz in ((-24,-24),(17,-24),(-24,17),(17,17)): spire(v,tx,tz,tx+7,tz+7,1,11,pal,4)
    for tx,tz in ((-8,18),(4,18)): spire(v,tx,tz,tx+4,tz+6,1,9,pal,3)
    house(v,-7,-20,15,10,'south',pal,floors=1,chimney=True)
    for x in range(10,17):
        for z in range(-8,-1): v.set(x,0,z,'minecraft:dirt_path')
    for px,pz in ((10,-8),(16,-8),(10,-2),(16,-2),(13,-8),(13,-2)):
        for y in range(1,5): v.set(px,y,pz,pal['log'])
    for x in range(9,18):
        for z in range(-9,-1): v.set(x,5,z,pal['roof_block'])
        v.set(x,6,-9,stair(pal['roof_stairs'],'north')); v.set(x,6,-1,stair(pal['roof_stairs'],'south'))
    v.set(16,1,-7,'minecraft:furnace[facing=west,lit=true]'); v.set(16,1,-6,'minecraft:blast_furnace[facing=west,lit=true]')
    v.set(11,1,-4,'minecraft:anvil[facing=north]'); v.set(12,1,-4,CHEST('south')); v.set(13,1,-4,BARREL); v.set(14,1,-7,'minecraft:stonecutter[facing=north]')
    v.set(-2,1,6,CAMP('north')); v.set(2,1,10,CAMP('north'))
    for bx,bz,fc in ((-4,6,'east'),(0,7,'south'),(-1,4,'north')): v.set(bx,1,bz,stair(pal['wood_stairs'],fc))
    for tx,tz in ((-17,-6),(12,8),(-14,10)):
        for dx2,dz2 in ((0,0),(2,0),(0,2),(2,2)):
            v.set(tx+dx2,1,tz+dz2,pal['fence']); v.set(tx+dx2,2,tz+dz2,pal['fence'])
        for dx2 in range(3):
            for dz2 in range(3): v.set(tx+dx2,3,tz+dz2,pal['accent'] if (dx2+dz2)%2==0 else pal['accent2'])
        v.set(tx+1,1,tz+1,HAY)
    for x in range(-19,-9):
        v.set(x,1,6,pal['fence']); v.set(x,1,15,pal['fence'])
    for z in range(6,16):
        v.set(-19,1,z,pal['fence']); v.set(-10,1,z,pal['fence'])
    v.set(-17,1,6,None); v.set(-16,1,6,None)
    for hx,hz in ((-17,12),(-16,12),(-12,7)):
        v.set(hx,1,hz,HAY); v.set(hx,2,hz,HAY)
    v.set(-11,1,14,'minecraft:water_cauldron[level=3]')
    for hx,hz in ((9,4),(10,4),(9,5)): v.set(hx,1,hz,HAY)
    for bx,bz in ((-6,4),(-5,4),(6,12)): v.set(bx,1,bz,BARREL)
    for lx,lz in ((0,12),(-22,-4),(4,20),(-4,21),(20,0),(0,-22)):
        if abs(lx)<=22 and abs(lz)<=22: lamp(v,lx,lz,pal,3)
    for rx,rz in ((10,26),(11,26),(12,26),(-12,26),(-13,26),(-27,-8),(-27,-7),(-27,-6),(26,-12),(26,-11)):
        for y in (1,2): v.set(rx,y,rz,'minecraft:mossy_cobblestone' if (rx+rz+y)%2 else 'minecraft:cracked_stone_bricks')
    for tx,tz in ((-29,28),(29,28),(29,-29),(-29,-29),(-29,10),(29,8)): tree_spot(v,tx,tz,pal,2,4)
    return v

CAP_XY={'ardenwald':(-2200,0),'solvein':(2200,0),'liria':(0,2200),'north':(0,-2000)}
NAMES={'hub':'Последний очаг','ardenwald':'Ордхейм','solvein':'Морнвейл','liria':'Бриархольм','north':'Чёрный Редут'}
OBEL={'hub':'-13 ~1 ~-5','ardenwald':'10 ~1 ~-6','solvein':'10 ~1 ~-6','liria':'10 ~1 ~-6','north':'5 ~1 ~4'}

def write_site(site,v,tiles_x,fr,way):
    tname={'hub':'hub','north':'outpost_north'}.get(site,f'cap_{site}')
    half=64 if tiles_x==4 else 32
    tiles,stats=g.write_city_templates(tname,v,-half,-half,tiles_x,tiles_x)
    lines=[]
    for b in fill_boxes(half,-10,-1,half,chunk=32,ystep=8): lines.append('fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:stone'%b)
    for b in fill_boxes(half,0,46,half,chunk=32,ystep=24): lines.append('fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:air'%b)
    for tn,dx,dz,dy in tiles: lines.append(f'place template darkrpg:{tn} ~{dx} ~{dy} ~{dz}')
    lines += ['# waystone obelisk', f'waystones place {way} waystone {NAMES[site]}']
    fn(f'build/{site}/place_now',lines)
    fn(f'build/{site}/place',[f'execute at @e[tag=darkrpg_site_{site},limit=1] run function darkrpg:build/{site}/place_now',f'schedule function darkrpg:build/{site}/finish 10t'])
    fin=[f'forceload remove {-fr} {-fr} {fr} {fr}']
    if site=='hub': fin.append('function darkrpg:build/hub/welcome')
    fn(f'build/{site}/finish',fin)
    return len(v.b),len(tiles),sum(s[3] for s in stats)

def main():
    for d in ('hub','cap_ardenwald','cap_solvein','cap_liria','outpost_north'):
        p=os.path.join(g.DIR_ST,d)
        if os.path.isdir(p): shutil.rmtree(p)
    out=[]
    for site in ('ardenwald','solvein','liria'):
        out.append((site,)+write_site(site,capital(site,{'ardenwald':1,'solvein':2,'liria':3}[site]),4,76,OBEL[site]))
    out.append(('north',)+write_site('north',outpost(),2,44,OBEL['north']))
    out.append(('hub',)+write_site('hub',hub(),4,76,OBEL['hub']))
    for o in out: print(o)
    for site,(x,z) in CAP_XY.items():
        fr=76 if site!='north' else 44
        fn(f'build/{site}/start',[f'scoreboard players set #built_{site} darkrpg.state 1',f'forceload add {-fr} {-fr} {fr} {fr}',f'schedule function darkrpg:build/{site}/position 20t'])
        fn(f'build/{site}/position',[f'execute unless loaded {x} 0 {z} run schedule function darkrpg:build/{site}/position 20t',f'execute if loaded {x} 0 {z} run function darkrpg:build/{site}/spawn'])
        fn(f'build/{site}/spawn',[f'execute unless entity @e[tag=darkrpg_site_{site},limit=1] run summon marker {x} 0 {z} {{Tags:["darkrpg_site","darkrpg_site_{site}"]}}',
            f'execute store result entity @e[tag=darkrpg_site_{site},limit=1] Pos[1] double 1 run scoreboard players get #base_y darkrpg.state',
            f'execute unless entity @e[tag=darkrpg_probe_{site},limit=1] run summon armor_stand {x} 250 {z} {{Tags:["darkrpg_probe_{site}"],NoGravity:0b,Invulnerable:1b,Invisible:1b}}',
            f'schedule function darkrpg:build/{site}/probe 100t'])
        fn(f'build/{site}/probe',[f'execute unless entity @e[tag=darkrpg_probe_{site},limit=1] run schedule function darkrpg:build/{site}/probe 20t',
            f'execute if entity @e[tag=darkrpg_probe_{site},limit=1] store result entity @e[tag=darkrpg_site_{site},limit=1] Pos[1] double 1 run data get entity @e[tag=darkrpg_probe_{site},limit=1] Pos[1]',
            f'execute if entity @e[tag=darkrpg_probe_{site},limit=1] run kill @e[tag=darkrpg_probe_{site}]',
            f'execute if entity @e[tag=darkrpg_site_{site},limit=1] run schedule function darkrpg:build/{site}/place 5t'])
    fn('build/hub/start',['scoreboard players set #built_hub darkrpg.state 1','forceload add -76 -76 76 76','schedule function darkrpg:build/hub/position 20t'])
    fn('build/hub/position',['execute unless loaded 0 0 0 run schedule function darkrpg:build/hub/position 20t','execute if loaded 0 0 0 run function darkrpg:build/hub/spawn'])
    fn('build/hub/spawn',['execute unless entity @e[tag=darkrpg_site_hub,limit=1] run summon marker 0 0 0 {Tags:["darkrpg_site","darkrpg_site_hub"]}',
        'execute store result entity @e[tag=darkrpg_site_hub,limit=1] Pos[1] double 1 run scoreboard players get #base_y darkrpg.state',
        'schedule function darkrpg:build/hub/place 5t'])
    print('functions updated')

main()
