import sys, json
sys.argv = [sys.argv[0]]
exec(open('/workspace/assets_lowpoly/_src/compose.py').read().split("if __name__")[0])
ROOT = '/workspace/assets_v2'
T = {'real_characters': 'Realistic low-poly: Characters', 'real_kitchen': 'Realistic low-poly: Kitchen', 'real_bathroom': 'Realistic low-poly: Bathroom',
     'real_backyard': 'Realistic low-poly: Backyard', 'real_garage': 'Realistic low-poly: Garage', 'real_office': 'Realistic low-poly: Office',
     'real_characters2': 'Realistic low-poly: Characters 2', 'real_animals': 'Realistic low-poly: Animals', 'real_livingroom': 'Realistic low-poly: Living Room',
     'real_kidsbedroom': "Realistic low-poly: Kid's Bedroom", 'real_porch': 'Realistic low-poly: Front Porch', 'real_store': 'Realistic low-poly: Convenience Store',
     'real_street_night': 'Realistic low-poly: Street at Night',
     'toon_characters': 'Cartoon low-poly: Characters', 'toon_classroom': 'Cartoon low-poly: Classroom', 'toon_grocery': 'Cartoon low-poly: Grocery',
     'toon_desert': 'Cartoon low-poly: Desert', 'toon_vehicles': 'Cartoon low-poly: Vehicles'}
for p, t in T.items():
    sheet(p, t + ' (v2)', 6)
