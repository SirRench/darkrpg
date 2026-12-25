# -*- coding: utf-8 -*-
"""Generate Bountiful bounty pools for DarkRPG (balanced worth, no currency blocks)."""
import os, io, json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OUT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg', 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'bountiful', 'bounty_pools', 'bountiful')
os.makedirs(OUT, exist_ok=True)

def it(content, mn, mx, worth, rarity=None, wm=None, nbt=None, forbids=None):
    d = {"type": "item", "content": content, "amount": {"min": mn, "max": mx}, "unitWorth": worth}
    if rarity: d["rarity"] = rarity
    if wm is not None: d["weightMult"] = wm
    if nbt: d["nbt"] = nbt
    if forbids: d["forbids"] = [{"type": "item", "content": f} for f in forbids]
    return d

def itag(tag, mn, mx, worth, rarity=None, wm=None):
    d = {"type": "item_tag", "content": tag, "amount": {"min": mn, "max": mx}, "unitWorth": worth}
    if rarity: d["rarity"] = rarity
    if wm is not None: d["weightMult"] = wm
    return d

def ent(kind, mn, mx, worth, tmult, wm):
    return {"type": "entity", "timeMult": tmult, "content": kind, "amount": {"min": mn, "max": mx}, "unitWorth": worth, "weightMult": wm}

def crit(kind, mn, mx, worth, rarity=None, wm=None, tmult=None):
    d = {"type": "criteria", "content": kind, "amount": {"min": mn, "max": mx}, "unitWorth": worth}
    if rarity: d["rarity"] = rarity
    if wm is not None: d["weightMult"] = wm
    if tmult is not None: d["timeMult"] = tmult
    return d

POOLS = {}

# ---------- shared objectives ----------
POOLS['_all_objs'] = {
    'all_obj_zombie': ent('minecraft:zombie', 1, 3, 250, 6.0, 0.15),
    'all_obj_skeleton': ent('minecraft:skeleton', 1, 3, 260, 6.0, 0.15),
    'all_obj_spider': ent('minecraft:spider', 1, 3, 275, 6.0, 0.12),
    'all_obj_creeper': ent('minecraft:creeper', 1, 2, 550, 7.0, 0.12),
}

POOLS['_metal_objs'] = {
    'metal_obj_coal': it('minecraft:coal', 6, 16, 25, wm=0.8),
    'metal_obj_raw_copper': it('minecraft:raw_copper', 6, 16, 45, wm=0.7),
    'metal_obj_raw_iron': it('minecraft:raw_iron', 4, 12, 65, wm=0.8),
    'metal_obj_iron_ingot': it('minecraft:iron_ingot', 3, 8, 85, wm=0.8),
    'metal_obj_raw_gold': it('minecraft:raw_gold', 2, 6, 120, 'UNCOMMON', 0.4),
    'metal_obj_gold_ingot': it('minecraft:gold_ingot', 2, 4, 150, 'UNCOMMON', 0.3),
    'metal_obj_iron_bars': it('minecraft:iron_bars', 4, 12, 30, wm=0.5),
    'metal_obj_chain': it('minecraft:chain', 2, 8, 40, wm=0.4),
    'metal_obj_diamond': it('minecraft:diamond', 1, 1, 2500, 'RARE', 0.15),
    'metal_obj_netherite_scrap': it('minecraft:netherite_scrap', 1, 2, 1800, 'RARE', 0.08),
    'metal_obj_netherite_ingot': it('minecraft:netherite_ingot', 1, 1, 6500, 'RARE', 0.03),
}

# ---------- shared rewards ----------
POOLS['_all_rews'] = {
    'all_rew_copper_small': it('coinsje:copper_coin', 2, 5, 100, wm=1.8),
    'all_rew_copper_mid': it('coinsje:copper_coin', 6, 12, 100, wm=1.1),
    'all_rew_iron_coin': it('coinsje:iron_coin', 1, 1, 900, 'UNCOMMON', 0.9),
    'all_rew_iron_coins': it('coinsje:iron_coin', 2, 2, 900, 'UNCOMMON', 0.2),
    'all_rew_gold_coin': it('coinsje:gold_coin', 1, 1, 8100, 'RARE', 0.35),
    'all_rew_decree': it('bountiful:decree', 1, 1, 600, 'UNCOMMON', 0.12),
    'all_rew_torch': it('minecraft:torch', 8, 16, 15, wm=0.7),
    'all_rew_arrow': it('minecraft:arrow', 8, 16, 6, wm=0.7),
}

# ---------- farmer ----------
POOLS['farmer_objs'] = {
    'farmer_obj_wheat': it('minecraft:wheat', 8, 24, 30, wm=0.8),
    'farmer_obj_carrot': it('minecraft:carrot', 8, 24, 25, wm=0.8),
    'farmer_obj_potato': it('minecraft:potato', 8, 24, 25, wm=0.8),
    'farmer_obj_beetroot': it('minecraft:beetroot', 6, 18, 30, wm=0.6),
    'farmer_obj_pumpkin': it('minecraft:pumpkin', 2, 6, 120, wm=0.5),
    'farmer_obj_melon_slice': it('minecraft:melon_slice', 8, 24, 25, wm=0.5),
    'farmer_obj_bone_meal': it('minecraft:bone_meal', 6, 24, 15, wm=0.5),
    'farmer_obj_cabbage': it('farmersdelight:cabbage', 3, 9, 35, wm=0.8),
    'farmer_obj_tomato': it('farmersdelight:tomato', 4, 12, 30, wm=0.8),
    'farmer_obj_onion': it('farmersdelight:onion', 4, 12, 30, wm=0.8),
    'farmer_obj_rice': it('farmersdelight:rice', 6, 18, 25, wm=0.6),
    'farmer_obj_cabbage_seeds': it('farmersdelight:cabbage_seeds', 2, 6, 20, wm=0.5),
    'farmer_obj_tomato_seeds': it('farmersdelight:tomato_seeds', 2, 6, 20, wm=0.5),
    'farmer_obj_baked_potato': it('minecraft:baked_potato', 8, 16, 60, 'UNCOMMON', 0.5),
    'farmer_obj_golden_carrot': it('minecraft:golden_carrot', 6, 12, 450, 'RARE', 0.12),
}
POOLS['farmer_rews'] = {
    'farmer_rew_bread': it('minecraft:bread', 2, 8, 35, wm=0.9),
    'farmer_rew_apple': it('minecraft:apple', 2, 6, 35, wm=0.6),
    'farmer_rew_baked_potato': it('minecraft:baked_potato', 2, 6, 45, wm=0.7),
    'farmer_rew_cookie': it('minecraft:cookie', 4, 12, 12, wm=0.5),
    'farmer_rew_fruit_salad': it('farmersdelight:fruit_salad', 1, 2, 90, wm=0.5),
    'farmer_rew_pumpkin_slice': it('farmersdelight:pumpkin_slice', 2, 6, 25, wm=0.5),
    'farmer_rew_cabbage_seeds': it('farmersdelight:cabbage_seeds', 2, 4, 20, wm=0.4),
    'farmer_rew_tomato_seeds': it('farmersdelight:tomato_seeds', 2, 4, 20, wm=0.4),
    'farmer_rew_vegetable_soup': it('farmersdelight:vegetable_soup', 1, 2, 140, 'UNCOMMON', 0.5),
    'farmer_rew_beef_stew': it('farmersdelight:beef_stew', 1, 2, 180, 'UNCOMMON', 0.45),
    'farmer_rew_cabbage_rolls': it('farmersdelight:cabbage_rolls', 2, 4, 130, 'UNCOMMON', 0.45),
    'farmer_rew_stuffed_potato': it('farmersdelight:stuffed_potato', 2, 4, 150, 'UNCOMMON', 0.4),
    'farmer_rew_honey_bottle': it('minecraft:honey_bottle', 1, 2, 200, 'UNCOMMON', 0.35),
    'farmer_rew_apple_pie_slice': it('farmersdelight:apple_pie_slice', 2, 4, 100, 'UNCOMMON', 0.4),
    'farmer_rew_roast_chicken': it('farmersdelight:roast_chicken', 1, 1, 850, 'RARE', 0.25),
    'farmer_rew_shepherds_pie': it('farmersdelight:shepherds_pie', 1, 1, 900, 'RARE', 0.25),
    'farmer_rew_cake': it('minecraft:cake', 1, 1, 800, 'RARE', 0.25),
}

# ---------- butcher ----------
POOLS['butcher_objs'] = {
    'butcher_obj_chicken': it('minecraft:chicken', 4, 12, 35, wm=0.8),
    'butcher_obj_porkchop': it('minecraft:porkchop', 4, 12, 40, wm=0.8),
    'butcher_obj_beef': it('minecraft:beef', 4, 12, 45, wm=0.8),
    'butcher_obj_mutton': it('minecraft:mutton', 4, 12, 40, wm=0.8),
    'butcher_obj_rabbit': it('minecraft:rabbit', 2, 6, 50, wm=0.5),
    'butcher_obj_egg': it('minecraft:egg', 8, 24, 10, wm=0.6),
    'butcher_obj_cooked_porkchop': it('minecraft:cooked_porkchop', 3, 8, 70, wm=0.6),
    'butcher_obj_cooked_chicken': it('minecraft:cooked_chicken', 3, 8, 65, wm=0.6),
    'butcher_obj_cooked_beef': it('minecraft:cooked_beef', 3, 8, 75, wm=0.6),
    'butcher_obj_cooked_mutton': it('minecraft:cooked_mutton', 3, 8, 70, wm=0.6),
    'butcher_obj_hoglin_loin': it('nethersdelight:hoglin_loin', 2, 6, 60, wm=0.5),
    'butcher_obj_hoglin_sirloin': it('nethersdelight:hoglin_sirloin', 2, 4, 100, 'UNCOMMON', 0.4),
    'butcher_obj_grilled_strider': it('nethersdelight:grilled_strider', 1, 3, 120, 'UNCOMMON', 0.35),
    'butcher_obj_hoglin_roast': it('nethersdelight:plate_of_stuffed_hoglin_roast', 1, 1, 5500, 'RARE', 0.08),
    'butcher_obj_hoglin_ham': it('nethersdelight:plate_of_stuffed_hoglin_ham', 1, 2, 2800, 'RARE', 0.1),
}
POOLS['butcher_rews'] = {
    'butcher_rew_cooked_porkchop': it('minecraft:cooked_porkchop', 2, 6, 70, wm=0.9),
    'butcher_rew_cooked_chicken': it('minecraft:cooked_chicken', 2, 6, 65, wm=0.9),
    'butcher_rew_cooked_beef': it('minecraft:cooked_beef', 2, 6, 75, wm=0.8),
    'butcher_rew_cooked_mutton': it('minecraft:cooked_mutton', 2, 6, 70, wm=0.8),
    'butcher_rew_leather': it('minecraft:leather', 2, 6, 60, wm=0.7),
    'butcher_rew_feather': it('minecraft:feather', 4, 12, 15, wm=0.5),
    'butcher_rew_rabbit_stew': it('minecraft:rabbit_stew', 1, 2, 200, wm=0.4),
    'butcher_rew_hoglin_ear': it('nethersdelight:hoglin_ear', 1, 2, 60, wm=0.4),
    'butcher_rew_nether_skewer': it('nethersdelight:nether_skewer', 1, 2, 180, 'UNCOMMON', 0.5),
    'butcher_rew_magma_gelatin': it('nethersdelight:magma_gelatin', 1, 3, 150, 'UNCOMMON', 0.45),
    'butcher_rew_grilled_strider': it('nethersdelight:grilled_strider', 1, 2, 150, 'UNCOMMON', 0.45),
    'butcher_rew_strider_moss_stew': it('nethersdelight:strider_moss_stew', 1, 1, 250, 'UNCOMMON', 0.4),
    'butcher_rew_hoglin_sirloin': it('nethersdelight:hoglin_sirloin', 2, 3, 100, 'UNCOMMON', 0.4),
    'butcher_rew_hoglin_roast': it('nethersdelight:plate_of_stuffed_hoglin_roast', 1, 1, 1200, 'RARE', 0.2),
    'butcher_rew_hoglin_ham': it('nethersdelight:plate_of_stuffed_hoglin_ham', 1, 1, 900, 'RARE', 0.2),
}

# ---------- cleric ----------
POOLS['cleric_objs'] = {
    'cleric_obj_rotten_flesh': it('minecraft:rotten_flesh', 16, 48, 10, wm=0.7),
    'cleric_obj_bone': it('minecraft:bone', 8, 24, 12, wm=0.5),
    'cleric_obj_spider_eye': it('minecraft:spider_eye', 4, 12, 25, wm=0.5),
    'cleric_obj_gunpowder': it('minecraft:gunpowder', 4, 12, 35, wm=0.5),
    'cleric_obj_nether_wart': it('minecraft:nether_wart', 8, 24, 15, wm=0.6),
    'cleric_obj_glass_bottle': it('minecraft:glass_bottle', 4, 12, 12, wm=0.6),
    'cleric_obj_glowstone_dust': it('minecraft:glowstone_dust', 4, 12, 50, wm=0.5),
    'cleric_obj_magma_cream': it('minecraft:magma_cream', 2, 6, 120, 'UNCOMMON', 0.45),
    'cleric_obj_blaze_powder': it('minecraft:blaze_powder', 2, 4, 150, 'UNCOMMON', 0.4),
    'cleric_obj_blaze_rod': it('minecraft:blaze_rod', 1, 2, 300, 'UNCOMMON', 0.4),
    'cleric_obj_rabbit_foot': it('minecraft:rabbit_foot', 1, 2, 250, 'UNCOMMON', 0.3),
    'cleric_obj_common_ink': it('irons_spellbooks:common_ink', 2, 6, 100, wm=0.6),
    'cleric_obj_uncommon_ink': it('irons_spellbooks:uncommon_ink', 1, 3, 250, 'UNCOMMON', 0.4),
    'cleric_obj_arcane_essence': it('irons_spellbooks:arcane_essence', 1, 3, 350, 'UNCOMMON', 0.35),
    'cleric_obj_blood_vial': it('irons_spellbooks:blood_vial', 1, 3, 300, 'UNCOMMON', 0.35),
    'cleric_obj_ghast_tear': it('minecraft:ghast_tear', 2, 4, 900, 'RARE', 0.12),
    'cleric_obj_ender_pearl': it('minecraft:ender_pearl', 2, 4, 900, 'RARE', 0.12),
    'cleric_obj_cure_zombie': crit('minecraft:cured_zombie_villager', 1, 1, 5500, 'RARE', 0.06, 4.0),
}
POOLS['cleric_rews'] = {
    'cleric_rew_glowstone_dust': it('minecraft:glowstone_dust', 2, 6, 50, wm=0.7),
    'cleric_rew_lapis': it('minecraft:lapis_lazuli', 2, 6, 40, wm=0.6),
    'cleric_rew_glass_bottle': it('minecraft:glass_bottle', 4, 8, 12, wm=0.6),
    'cleric_rew_magma_cream': it('minecraft:magma_cream', 1, 3, 120, wm=0.5),
    'cleric_rew_potion_heals': it('minecraft:potion', 1, 2, 120, wm=0.6, nbt='{Potion:"minecraft:healing"}'),
    'cleric_rew_common_ink': it('irons_spellbooks:common_ink', 2, 4, 100, 'UNCOMMON', 0.5),
    'cleric_rew_uncommon_ink': it('irons_spellbooks:uncommon_ink', 1, 2, 250, 'UNCOMMON', 0.4),
    'cleric_rew_arcane_essence': it('irons_spellbooks:arcane_essence', 1, 2, 350, 'UNCOMMON', 0.35),
    'cleric_rew_blood_vial': it('irons_spellbooks:blood_vial', 1, 2, 300, 'UNCOMMON', 0.35),
    'cleric_rew_potion_fire_resist': it('minecraft:potion', 1, 1, 200, 'UNCOMMON', 0.35, nbt='{Potion:"minecraft:fire_resistance"}'),
    'cleric_rew_potion_regen': it('minecraft:potion', 1, 1, 250, 'UNCOMMON', 0.35, nbt='{Potion:"minecraft:regeneration"}'),
    'cleric_rew_xp_bottle': it('minecraft:experience_bottle', 2, 4, 150, 'UNCOMMON', 0.4),
    'cleric_rew_rare_ink': it('irons_spellbooks:rare_ink', 1, 2, 700, 'RARE', 0.4),
    'cleric_rew_ender_pearl': it('minecraft:ender_pearl', 1, 2, 1000, 'RARE', 0.35),
    'cleric_rew_ghast_tear': it('minecraft:ghast_tear', 1, 2, 800, 'RARE', 0.3),
}

# ---------- fisherman ----------
POOLS['fisherman_objs'] = {
    'fisherman_obj_string': it('minecraft:string', 8, 24, 15, wm=0.6),
    'fisherman_obj_cod': it('minecraft:cod', 4, 12, 45, wm=0.8),
    'fisherman_obj_salmon': it('minecraft:salmon', 3, 10, 55, wm=0.8),
    'fisherman_obj_tropical_fish': it('minecraft:tropical_fish', 2, 6, 80, wm=0.3),
    'fisherman_obj_pufferfish': it('minecraft:pufferfish', 1, 3, 100, wm=0.3),
    'fisherman_obj_cooked_cod': it('minecraft:cooked_cod', 3, 8, 80, wm=0.6),
    'fisherman_obj_cooked_salmon': it('minecraft:cooked_salmon', 3, 8, 85, wm=0.6),
    'fisherman_obj_cod_slice': it('farmersdelight:cod_slice', 4, 12, 25, wm=0.5),
    'fisherman_obj_salmon_slice': it('farmersdelight:salmon_slice', 4, 12, 30, wm=0.5),
    'fisherman_obj_cod_roll': it('farmersdelight:cod_roll', 1, 3, 90, wm=0.4),
    'fisherman_obj_salmon_roll': it('farmersdelight:salmon_roll', 1, 3, 90, wm=0.4),
    'fisherman_obj_kelp_roll': it('farmersdelight:kelp_roll', 1, 3, 80, wm=0.4),
    'fisherman_obj_nautilus_shell': it('minecraft:nautilus_shell', 1, 1, 500, 'UNCOMMON', 0.25),
    'fisherman_obj_heart_sea': it('minecraft:heart_of_the_sea', 1, 1, 5000, 'RARE', 0.08),
}
POOLS['fisherman_rews'] = {
    'fisherman_rew_cooked_cod': it('minecraft:cooked_cod', 3, 8, 75, wm=0.8),
    'fisherman_rew_cooked_salmon': it('minecraft:cooked_salmon', 2, 6, 85, wm=0.7),
    'fisherman_rew_cod_roll': it('farmersdelight:cod_roll', 1, 2, 110, wm=0.5),
    'fisherman_rew_salmon_roll': it('farmersdelight:salmon_roll', 1, 2, 110, wm=0.5),
    'fisherman_rew_kelp_roll_slice': it('farmersdelight:kelp_roll_slice', 1, 3, 60, wm=0.4),
    'fisherman_rew_baked_cod_stew': it('farmersdelight:baked_cod_stew', 1, 2, 180, 'UNCOMMON', 0.45),
    'fisherman_rew_fish_stew': it('farmersdelight:fish_stew', 1, 1, 200, 'UNCOMMON', 0.4),
    'fisherman_rew_cod_bucket': it('minecraft:cod_bucket', 1, 1, 350, 'UNCOMMON', 0.35),
    'fisherman_rew_name_tag': it('minecraft:name_tag', 1, 1, 600, 'UNCOMMON', 0.25),
    'fisherman_rew_nautilus_shell': it('minecraft:nautilus_shell', 1, 2, 500, 'UNCOMMON', 0.3),
    'fisherman_rew_heart_sea': it('minecraft:heart_of_the_sea', 1, 1, 4500, 'RARE', 0.18),
    'fisherman_rew_sponge': it('minecraft:sponge', 1, 1, 900, 'RARE', 0.25),
}

# ---------- fletcher ----------
POOLS['fletcher_objs'] = {
    'fletcher_obj_stick': it('minecraft:stick', 8, 32, 8, wm=0.7),
    'fletcher_obj_flint': it('minecraft:flint', 6, 16, 15, wm=0.7),
    'fletcher_obj_feather': it('minecraft:feather', 6, 18, 15, wm=0.7),
    'fletcher_obj_string': it('minecraft:string', 8, 24, 15, wm=0.6),
    'fletcher_obj_bone': it('minecraft:bone', 6, 18, 12, wm=0.5),
    'fletcher_obj_target': it('minecraft:target', 1, 2, 200, 'UNCOMMON', 0.25),
    'fletcher_obj_phantom_membrane': it('minecraft:phantom_membrane', 3, 6, 900, 'RARE', 0.12),
}
POOLS['fletcher_rews'] = {
    'fletcher_rew_arrow': it('minecraft:arrow', 12, 24, 4, wm=1.2),
    'fletcher_rew_flint': it('minecraft:flint', 6, 12, 15, wm=0.6),
    'fletcher_rew_feather': it('minecraft:feather', 6, 12, 15, wm=0.6),
    'fletcher_rew_stick': it('minecraft:stick', 8, 16, 8, wm=0.5),
    'fletcher_rew_bow': it('minecraft:bow', 1, 1, 350, 'UNCOMMON', 0.3, nbt='{Damage:0}'),
    'fletcher_rew_crossbow': it('minecraft:crossbow', 1, 1, 450, 'UNCOMMON', 0.3, nbt='{Damage:0}'),
    'fletcher_rew_spectral_arrow': it('minecraft:spectral_arrow', 4, 8, 35, 'UNCOMMON', 0.4),
    'fletcher_rew_tipped_healing': it('minecraft:tipped_arrow', 2, 4, 80, 'UNCOMMON', 0.4, nbt='{Potion:"minecraft:healing"}'),
    'fletcher_rew_tipped_harming': it('minecraft:tipped_arrow', 3, 5, 500, 'RARE', 0.35, nbt='{Potion:"minecraft:strong_harming"}'),
    'fletcher_rew_tipped_poison': it('minecraft:tipped_arrow', 3, 5, 500, 'RARE', 0.35, nbt='{Potion:"minecraft:strong_poison"}'),
}

# ---------- inventor ----------
POOLS['inventor_objs'] = {
    'inventor_obj_redstone': it('minecraft:redstone', 8, 24, 20, wm=0.8),
    'inventor_obj_slime_ball': it('minecraft:slime_ball', 4, 12, 35, wm=0.6),
    'inventor_obj_gunpowder': it('minecraft:gunpowder', 4, 12, 35, wm=0.6),
    'inventor_obj_quartz': it('minecraft:quartz', 4, 12, 35, wm=0.5),
    'inventor_obj_slime_block': it('minecraft:slime_block', 1, 2, 350, 'UNCOMMON', 0.2),
    'inventor_obj_piston': it('minecraft:piston', 1, 2, 350, 'UNCOMMON', 0.2),
    'inventor_obj_dispenser': it('minecraft:dispenser', 1, 2, 450, 'UNCOMMON', 0.15),
    'inventor_obj_amethyst_shard': it('minecraft:amethyst_shard', 8, 16, 80, 'UNCOMMON', 0.3),
    'inventor_obj_redstone_block_bulk': it('minecraft:redstone_block', 8, 16, 400, 'RARE', 0.06),
}
POOLS['inventor_rews'] = {
    'inventor_rew_redstone': it('minecraft:redstone', 8, 16, 20, wm=1.0),
    'inventor_rew_redstone_torch': it('minecraft:redstone_torch', 4, 8, 20, wm=0.5),
    'inventor_rew_slime_ball': it('minecraft:slime_ball', 2, 6, 35, wm=0.5),
    'inventor_rew_repeater': it('minecraft:repeater', 1, 2, 120, wm=0.4),
    'inventor_rew_comparator': it('minecraft:comparator', 1, 2, 220, 'UNCOMMON', 0.4),
    'inventor_rew_observer': it('minecraft:observer', 1, 2, 300, 'UNCOMMON', 0.35),
    'inventor_rew_piston': it('minecraft:piston', 1, 2, 300, 'UNCOMMON', 0.35),
    'inventor_rew_sticky_piston': it('minecraft:sticky_piston', 1, 2, 450, 'UNCOMMON', 0.3),
    'inventor_rew_dispenser': it('minecraft:dispenser', 1, 2, 450, 'UNCOMMON', 0.3),
    'inventor_rew_redstone_lamp': it('minecraft:redstone_lamp', 1, 2, 350, 'UNCOMMON', 0.3),
    'inventor_rew_observer_pack': it('minecraft:observer', 2, 4, 300, 'RARE', 0.25),
}

# ---------- leatherer ----------
POOLS['leatherer_objs'] = {
    'leatherer_obj_leather': it('minecraft:leather', 6, 16, 60, wm=0.8),
    'leatherer_obj_rabbit_hide': it('minecraft:rabbit_hide', 2, 8, 60, wm=0.5),
    'leatherer_obj_string': it('minecraft:string', 8, 24, 15, wm=0.5),
    'leatherer_obj_rabbit_foot': it('minecraft:rabbit_foot', 1, 2, 250, 'UNCOMMON', 0.3),
    'leatherer_obj_phantom_membrane': it('minecraft:phantom_membrane', 1, 4, 300, 'UNCOMMON', 0.35),
    'leatherer_obj_hoglin_hide': it('nethersdelight:hoglin_hide', 1, 4, 300, 'UNCOMMON', 0.35),
    'leatherer_obj_scute_bulk': it('minecraft:scute', 6, 10, 250, 'RARE', 0.1),
}
POOLS['leatherer_rews'] = {
    'leatherer_rew_leather': it('minecraft:leather', 2, 6, 60, wm=0.9),
    'leatherer_rew_rabbit_hide': it('minecraft:rabbit_hide', 1, 4, 60, wm=0.5),
    'leatherer_rew_string': it('minecraft:string', 4, 12, 15, wm=0.5),
    'leatherer_rew_leather_helm': it('minecraft:leather_helmet', 1, 1, 250, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:leather']),
    'leatherer_rew_leather_chest': it('minecraft:leather_chestplate', 1, 1, 450, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:leather']),
    'leatherer_rew_leather_legs': it('minecraft:leather_leggings', 1, 1, 400, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:leather']),
    'leatherer_rew_leather_boots': it('minecraft:leather_boots', 1, 1, 200, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:leather']),
    'leatherer_rew_turtle_helmet': it('minecraft:turtle_helmet', 1, 1, 700, 'UNCOMMON', 0.25),
    'leatherer_rew_saddle': it('minecraft:saddle', 1, 1, 1500, 'RARE', 0.3),
    'leatherer_rew_horse_armor': it('minecraft:leather_horse_armor', 1, 1, 900, 'RARE', 0.2),
}

# ---------- librarian ----------
POOLS['librarian_objs'] = {
    'librarian_obj_paper': it('minecraft:paper', 8, 24, 15, wm=0.8),
    'librarian_obj_book': it('minecraft:book', 2, 8, 60, wm=0.7),
    'librarian_obj_ink_sac': it('minecraft:ink_sac', 4, 12, 25, wm=0.7),
    'librarian_obj_feather': it('minecraft:feather', 4, 12, 15, wm=0.5),
    'librarian_obj_sugar_cane': it('minecraft:sugar_cane', 8, 24, 12, wm=0.7),
    'librarian_obj_glow_ink_sac': it('minecraft:glow_ink_sac', 1, 3, 120, 'UNCOMMON', 0.3),
    'librarian_obj_common_ink': it('irons_spellbooks:common_ink', 2, 6, 100, wm=0.6),
    'librarian_obj_uncommon_ink': it('irons_spellbooks:uncommon_ink', 1, 3, 250, 'UNCOMMON', 0.4),
    'librarian_obj_blank_rune': it('irons_spellbooks:blank_rune', 1, 3, 250, 'UNCOMMON', 0.3),
    'librarian_obj_rare_ink': it('irons_spellbooks:rare_ink', 1, 3, 700, 'RARE', 0.2),
    'librarian_obj_bookshelf_bulk': it('minecraft:bookshelf', 12, 20, 200, 'RARE', 0.08),
}
POOLS['librarian_rews'] = {
    'librarian_rew_paper': it('minecraft:paper', 4, 12, 15, wm=0.8),
    'librarian_rew_book': it('minecraft:book', 2, 4, 60, wm=0.6),
    'librarian_rew_feather': it('minecraft:feather', 4, 8, 15, wm=0.5),
    'librarian_rew_ink_sac': it('minecraft:ink_sac', 2, 6, 25, wm=0.5),
    'librarian_rew_bookshelf': it('minecraft:bookshelf', 1, 2, 300, 'UNCOMMON', 0.35),
    'librarian_rew_lectern': it('minecraft:lectern', 1, 1, 300, 'UNCOMMON', 0.3),
    'librarian_rew_common_ink': it('irons_spellbooks:common_ink', 2, 4, 100, 'UNCOMMON', 0.5),
    'librarian_rew_uncommon_ink': it('irons_spellbooks:uncommon_ink', 1, 2, 250, 'UNCOMMON', 0.4),
    'librarian_rew_blank_rune': it('irons_spellbooks:blank_rune', 1, 2, 250, 'UNCOMMON', 0.35),
    'librarian_rew_rare_ink': it('irons_spellbooks:rare_ink', 1, 1, 700, 'RARE', 0.35),
    'librarian_rew_bookshelf_bulk': it('minecraft:bookshelf', 4, 8, 300, 'RARE', 0.3),
}

# ---------- mapper ----------
POOLS['mapper_objs'] = {
    'mapper_obj_paper': it('minecraft:paper', 12, 32, 15, wm=0.8),
    'mapper_obj_glass': it('minecraft:glass', 6, 16, 30, wm=0.5),
    'mapper_obj_quartz': it('minecraft:quartz', 4, 12, 35, wm=0.5),
    'mapper_obj_ink_sac': it('minecraft:ink_sac', 4, 12, 25, wm=0.5),
    'mapper_obj_charcoal': it('minecraft:charcoal', 8, 16, 25, wm=0.5),
    'mapper_obj_compass': it('minecraft:compass', 1, 1, 300, 'UNCOMMON', 0.3),
    'mapper_obj_lantern': it('minecraft:lantern', 1, 3, 100, 'UNCOMMON', 0.35),
    'mapper_obj_quartz_block': it('minecraft:quartz_block', 4, 8, 350, 'RARE', 0.1),
}
POOLS['mapper_rews'] = {
    'mapper_rew_paper': it('minecraft:paper', 4, 12, 15, wm=0.8),
    'mapper_rew_glass': it('minecraft:glass', 4, 8, 30, wm=0.5),
    'mapper_rew_item_frame': it('minecraft:item_frame', 1, 3, 80, wm=0.5),
    'mapper_rew_black_dye': it('minecraft:black_dye', 1, 3, 30, wm=0.4),
    'mapper_rew_map': it('minecraft:map', 1, 1, 150, 'UNCOMMON', 0.35),
    'mapper_rew_lantern': it('minecraft:lantern', 1, 2, 100, 'UNCOMMON', 0.4),
    'mapper_rew_quartz': it('minecraft:quartz', 4, 8, 35, 'UNCOMMON', 0.4),
    'mapper_rew_compass': it('minecraft:compass', 1, 1, 300, 'UNCOMMON', 0.3),
    'mapper_rew_spyglass': it('minecraft:spyglass', 1, 1, 900, 'RARE', 0.3),
    'mapper_rew_globe_pattern': it('minecraft:globe_banner_pattern', 1, 1, 900, 'RARE', 0.2),
    'mapper_rew_item_frame_bulk': it('minecraft:item_frame', 4, 8, 80, 'RARE', 0.25),
}

# ---------- shepherd ----------
POOLS['shepherd_objs'] = {
    'shepherd_obj_wool': itag('minecraft:wool', 8, 24, 25, wm=0.9),
    'shepherd_obj_wool_carpet': itag('minecraft:wool_carpets', 4, 12, 25, wm=0.4),
    'shepherd_obj_white_dye': it('minecraft:white_dye', 4, 12, 30, wm=0.5),
    'shepherd_obj_gray_dye': it('minecraft:gray_dye', 4, 12, 30, wm=0.5),
    'shepherd_obj_black_dye': it('minecraft:black_dye', 4, 12, 30, wm=0.5),
    'shepherd_obj_string': it('minecraft:string', 8, 24, 15, wm=0.5),
    'shepherd_obj_bed': itag('minecraft:beds', 1, 2, 300, 'UNCOMMON', 0.3),
    'shepherd_obj_banner': itag('minecraft:banners', 2, 4, 150, 'UNCOMMON', 0.3),
    'shepherd_obj_white_wool_bulk': it('minecraft:white_wool', 32, 64, 30, 'RARE', 0.15),
}
POOLS['shepherd_rews'] = {
    'shepherd_rew_wool': itag('minecraft:wool', 4, 12, 25, wm=0.8),
    'shepherd_rew_carpet': itag('minecraft:wool_carpets', 2, 6, 25, wm=0.4),
    'shepherd_rew_string': it('minecraft:string', 4, 8, 15, wm=0.5),
    'shepherd_rew_white_dye': it('minecraft:white_dye', 2, 6, 30, wm=0.45),
    'shepherd_rew_shears': it('minecraft:shears', 1, 1, 250, 'UNCOMMON', 0.4, nbt='{Damage:0}'),
    'shepherd_rew_white_bed': it('minecraft:white_bed', 1, 1, 300, 'UNCOMMON', 0.35),
    'shepherd_rew_lead': it('minecraft:lead', 1, 1, 150, 'UNCOMMON', 0.35),
    'shepherd_rew_banner': itag('minecraft:banners', 1, 2, 150, 'UNCOMMON', 0.3),
    'shepherd_rew_painting': it('minecraft:painting', 1, 2, 300, 'RARE', 0.25),
    'shepherd_rew_banner_bulk': itag('minecraft:banners', 3, 5, 150, 'RARE', 0.25),
}

# ---------- armorer ----------
POOLS['armorer_objs'] = {
    'armorer_obj_leather_helmet': it('minecraft:leather_helmet', 1, 2, 150, wm=0.5),
    'armorer_obj_leather_chestplate': it('minecraft:leather_chestplate', 1, 2, 220, wm=0.5),
    'armorer_obj_leather_leggings': it('minecraft:leather_leggings', 1, 2, 190, wm=0.5),
    'armorer_obj_leather_boots': it('minecraft:leather_boots', 1, 2, 120, wm=0.5),
    'armorer_obj_blast_furnace': it('minecraft:blast_furnace', 1, 1, 600, 'UNCOMMON', 0.2),
}
POOLS['armorer_rews'] = {
    'armorer_rew_coal': it('minecraft:coal', 4, 8, 25, wm=0.8),
    'armorer_rew_leather': it('minecraft:leather', 2, 4, 60, wm=0.6),
    'armorer_rew_iron_ingot': it('minecraft:iron_ingot', 1, 2, 85, wm=0.6),
    'armorer_rew_iron_helm': it('minecraft:iron_helmet', 1, 1, 650, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'armorer_rew_iron_chest': it('minecraft:iron_chestplate', 1, 1, 900, 'UNCOMMON', 0.35, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'armorer_rew_iron_legs': it('minecraft:iron_leggings', 1, 1, 800, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'armorer_rew_iron_boots': it('minecraft:iron_boots', 1, 1, 500, 'UNCOMMON', 0.45, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'armorer_rew_diamond': it('minecraft:diamond', 1, 1, 1800, 'RARE', 0.3),
}

# ---------- toolsmith ----------
POOLS['toolsmith_objs'] = {
    'toolsmith_obj_stick': it('minecraft:stick', 8, 24, 8, wm=0.7),
    'toolsmith_obj_flint': it('minecraft:flint', 4, 12, 15, wm=0.6),
    'toolsmith_obj_charcoal': it('minecraft:charcoal', 8, 16, 20, wm=0.5),
}
POOLS['toolsmith_rews'] = {
    'toolsmith_rew_stick': it('minecraft:stick', 8, 16, 8, wm=0.8),
    'toolsmith_rew_flint': it('minecraft:flint', 6, 12, 15, wm=0.7),
    'toolsmith_rew_coal': it('minecraft:coal', 4, 8, 25, wm=0.7),
    'toolsmith_rew_stone_pickaxe': it('minecraft:stone_pickaxe', 1, 1, 120, wm=0.45, nbt='{Damage:0}'),
    'toolsmith_rew_stone_axe': it('minecraft:stone_axe', 1, 1, 120, wm=0.45, nbt='{Damage:0}'),
    'toolsmith_rew_stone_shovel': it('minecraft:stone_shovel', 1, 1, 90, wm=0.4, nbt='{Damage:0}'),
    'toolsmith_rew_iron_pickaxe': it('minecraft:iron_pickaxe', 1, 1, 650, 'UNCOMMON', 0.35, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'toolsmith_rew_iron_axe': it('minecraft:iron_axe', 1, 1, 600, 'UNCOMMON', 0.35, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'toolsmith_rew_diamond_pickaxe': it('minecraft:diamond_pickaxe', 1, 1, 5500, 'RARE', 0.12, nbt='{Damage:0}'),
    'toolsmith_rew_diamond': it('minecraft:diamond', 1, 1, 1800, 'RARE', 0.25),
}

POOLS['_equip_rews'] = {
    'equip_rew_shield': it('minecraft:shield', 1, 1, 600, 'UNCOMMON', 0.5, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
}
POOLS['_gardening_rews'] = {
    'gardening_rew_stone_shovel': it('minecraft:stone_shovel', 1, 2, 100, wm=0.5, nbt='{Damage:0}'),
    'gardening_rew_stone_hoe': it('minecraft:stone_hoe', 1, 2, 120, wm=0.5, nbt='{Damage:0}'),
    'gardening_rew_iron_hoe': it('minecraft:iron_hoe', 1, 1, 600, 'UNCOMMON', 0.35, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
    'gardening_rew_iron_shovel': it('minecraft:iron_shovel', 1, 1, 450, 'UNCOMMON', 0.4, nbt='{Damage:0}', forbids=['minecraft:iron_ingot']),
}

# ---------- write ----------
allowed_rar = {None, 'UNCOMMON', 'RARE'}
for name, content in sorted(POOLS.items()):
    for k, v in content.items():
        assert v.get('rarity') in allowed_rar, (name, k, v.get('rarity'))
    doc = {"content": {k: content[k] for k in sorted(content)}}
    with io.open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('WROTE', name, len(content))

# summary + sanity checks
bad_contents = {'minecraft:copper_ingot', 'minecraft:anvil', 'minecraft:hopper', 'minecraft:iron_block', 'minecraft:dried_kelp_block', 'minecraft:copper_block'}
for name, content in sorted(POOLS.items()):
    for k, v in content.items():
        assert v['content'] not in bad_contents, (name, k, v['content'])
        if name.endswith('_objs'):
            mn = v['amount']['min'] * v['unitWorth']; mx = v['amount']['max'] * v['unitWorth']
            if v.get('rarity') == 'RARE' and mx < 2000:
                print('  NOTE rare task worth', name, k, mn, mx)
print('DONE pools:', len(POOLS))
