"""Which drawing joins the answer on a practice or quick-fire slide.

Key: (episode number, turn). For a practice question the turn is the one in its content entry;
for a quick-fire pair it is the turn that asks. The drawing only appears once the answer is spoken,
so it can show the answer lit up. Questions with no entry keep the full-width slide.
"""
from art import ANSWERS

ANSWERS.update({
 # Episode 1, quick-fire
 (1, 56): 'mm3:margin', (1, 58): 'mm3:markup', (1, 60): 'ds4:total', (1, 62): 'bv4:best',
 (1, 64): 'us3:t20', (1, 66): 'ruler:e5', (1, 68): 'testglance1:scored',
 # Episode 2, quick-fire
 (2, 64): 'vin:year', (2, 66): 'labels:jamb', (2, 68): 'cabs:crew', (2, 70): 'interchange:inter',
 (2, 72): 'turnover', (2, 76): 'fifo:new', (2, 78): 'po:doc',
 # Episode 3, practice
 (3, 47): 'cooling:thermostat', (3, 49): 'cooling:cap', (3, 51): 'timing:pump+tensioner+idler',
 (3, 53): 'fuelhose:good', (3, 55): 'ignition:cop', (3, 57): 'evap:cap', (3, 59): 'exhaust:o2up',
 # Episode 3, quick-fire
 (3, 62): 'timing:pump', (3, 64): 'gaskets:camplugs+vcgasket', (3, 66): 'cooling:thermostat',
 (3, 68): 'cooling:cap', (3, 70): 'ac-ot:evaporator', (3, 72): 'injector:orings', (3, 74): 'fuel:filter',
 (3, 76): 'pickup:pickup', (3, 78): 'ignition:cop', (3, 82): 'exhaust:hangers',
 (3, 84): 'egr:valve+intake', (3, 86): 'evap:cap', (3, 88): 'pcv:hose',
 # Episode 4, practice
 (4, 43): 'clutch:disc+plate+release', (4, 45): 'gearoil:gl5+synchro', (4, 47): 'atf:cvt',
 (4, 49): 'cvaxle:boots', (4, 51): 'driveline:diff', (4, 53): 'brakefluid:dot5',
 (4, 55): 'flares:compression', (4, 57): 'pads:set', (4, 59): 'align:camber+caster+toe', (4, 61): 'align:toe',
 # Episode 4, quick-fire
 (4, 64): 'clutch:release', (4, 66): 'clutch:pilot', (4, 68): 'gearoil:gl5+synchro', (4, 70): 'atf:cvt',
 (4, 72): 'driveline:ujoints', (4, 74): 'cvaxle:boots', (4, 76): 'driveline:diff', (4, 78): 'brakefluid:dot5',
 (4, 80): 'brakefluid:dot51', (4, 82): 'flares:compression', (4, 84): 'caliper:pins', (4, 86): 'drum:adjlever',
 (4, 88): 'align:camber+caster+toe', (4, 90): 'align:toe',
 # Episode 5, quick-fire
 (5, 46): 'ac-ot:accumulator', (5, 48): 'ac-txv:drier', (5, 50): 'refrig', (5, 52): 'acoil:poe',
 (5, 54): 'short:short', (5, 56): 'wire:w10', (5, 58): 'battery:cca', (5, 60): 'battery:case+posts',
 (5, 62): 'soc:v126', (5, 64): 'grades:g5', (5, 66): 'grades:g8', (5, 68): 'hosesize:id', (5, 70): 'belts:serp',
})
