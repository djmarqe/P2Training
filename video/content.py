# Slide content for The P2 Counter videos. Every fact is taken from the episode script.
# teach: (at_turn, src_turn, title, [(anchor_in_src_text or None, bullet)])
# practice: (d_turn, anchor, question, [choices], answer, why)

EP3 = dict(
 slug='ep3-under-the-hood', num=3, title='Under the hood',
 sub='Engine, cooling, fuel, ignition, exhaust, emissions',
 sections=[(0,'Vehicle systems, part 1',''),(2,'Engine mechanical','3 questions'),(10,'Cooling','2 questions'),
           (16,'Fuel','3 questions'),(24,'Ignition','3 questions'),(32,'Exhaust','2 questions'),
           (36,'Emissions','3 questions'),(46,'Practice questions',''),(62,'Quick-fire review',''),(90,'Up next','')],
 teach=[
  (1,1,'Sixteen questions in this episode',[
    ('Engine mechanical three','Engine mechanical: 3'),('cooling two','Cooling: 2'),('fuel three','Fuel: 3'),
    ('ignition three','Ignition: 3'),('exhaust two','Exhaust: 2'),('emissions three','Emissions: 3')]),
  (2,3,'Engine mechanical: know the major parts',[
    ('Block, crankshaft','Block, crankshaft, connecting rods, pistons and rings'),
    ('camshaft, cylinder head','Camshaft, cylinder head, valves, timing set'),
    ('oil pump, and gaskets','Oil pump and gaskets')]),
  (4,5,'Timing belts and chains',[
    ('A timing belt is','Timing belt: scheduled maintenance, typically 60,000 to 105,000 miles'),
    ('On an interference engine','Interference engine: a broken belt lets the valves hit the pistons'),
    ('A timing chain','Timing chain: generally lifetime, but it stretches. Guides and tensioner go with it'),
    ('Related sales on a timing belt job','Related sales: water pump, tensioner, idler pulleys, coolant'),
    ('The water pump is the big one','The water pump is the big one. It sits behind the belt')]),
  (6,7,'Gaskets and seals',[
    ('Head gasket failure','Head gasket failure: coolant loss, white smoke, milky oil, overheating'),
    ('A rear main seal','Rear main seal: leaks at the back of the block'),
    ('Both true','A complete gasket set can be the best value, and some gaskets only come in a set. Both true'),
    ('They come in the valve cover','Semi-circular cam plugs come in the valve cover gasket set')]),
  (8,9,'Bearings, plugs and oil',[
    ('Main bearings','Main bearings support the crankshaft. Rod bearings ride on the rod journals'),
    ('Core plugs','Core plugs (freeze plugs) seal the casting holes in the block'),
    ('The harmonic balancer','The harmonic balancer damps crankshaft vibration'),
    ('Oil is specified','Oil: SAE viscosity grade plus API service rating. Current gasoline rating is API SP'),
    ('Related sales on an oil change','Oil change related sales: filter, drain plug gasket, RTV if the pan comes off')]),
  (10,11,'Cooling system',[
    ('Radiator, pressure cap','Radiator, cap, thermostat, water pump, hoses, fan, overflow tank, heater core'),
    ('The thermostat controls','Thermostat controls operating temperature. Rated by opening temperature, commonly 180 or 195°F'),
    ('An engine that never warms up','Engine never warms up: thermostat stuck open'),
    ('The pressure cap raises','Pressure cap raises the boiling point about 3°F per psi'),
    ('The wrong cap','Wrong cap: overheating or a collapsed hose')]),
  (12,13,'Coolant types',[
    ('Conventional green','IAT, conventional green: about 2 years or 30,000 miles'),
    ('Orange OAT','OAT, orange, like Dex-Cool: 5 years or 150,000 miles'),
    ('And yellow or gold','HOAT: yellow or gold'),
    ("Don't mix them","Never mix types. Match the manufacturer's spec, not the color"),
    ('Mix concentrate','Mix concentrate 50/50 with distilled water. Never tap water')]),
  (14,15,'Related sales on a radiator',[
    ('Hoses, clamps','Hoses, clamps, cap, thermostat and gasket, coolant'),
    ('The answer is the evaporator','The EXCEPT answer: the evaporator'),
    ('The evaporator is an air','The evaporator is an A/C part in the dash. Not part of the cooling system')]),
  (16,17,'Fuel system',[
    ('Fuel tank, in-tank','Tank, in-tank electric pump and sending unit, filter, lines, rail, injectors, regulator'),
    ('Modern returnless','Returnless systems regulate pressure at the tank'),
    ('Older return systems','Return systems: regulator on the rail with a vacuum line'),
    ('Direct injection','GDI: very high rail pressure, with a cam-driven mechanical high-pressure pump')]),
  (18,19,'The injector seal',[
    ('O-rings','Port injectors seal with O-rings: one at the rail, one at the manifold'),
    ('Not a gasket','Not a gasket, not sealant, not the retaining clip'),
    ('Replace the O-rings','Replace the O-rings any time an injector comes out')]),
  (20,21,'The fuel pump related sale',[
    ('The fuel filter','The fuel filter. Pump and filter together, every time'),
    ('A clogged filter','A clogged filter starves the pump, and the debris is still in the system'),
    ('Also offer','Also offer the tank seal and the strainer sock'),
    ("It's not the vapor",'Not the vapor canister, the pressure regulator, or injectors')]),
  (22,23,'Fuel hose',[
    ('Fuel-rated hose is','Only fuel-rated hose goes on a fuel system'),
    ('Heater hose, vacuum','Heater hose, vacuum hose and generic rubber will fail. It is a fire risk'),
    ('And fuel injection hose','Injection hose is high pressure. Not interchangeable with carburetor hose'),
    ('If a question tempts','The cheaper hose is the wrong answer')]),
  (24,25,'Three generations of ignition',[
    ('Old distributor systems','Distributor: cap, rotor, plug wires, single coil'),
    ('Distributorless','DIS (waste spark): coil packs and plug wires. No cap, no rotor'),
    ('Coil on plug','Coil on plug (COP): one coil per plug. No plug wires')]),
  (26,27,"The trap: a part that doesn't exist",[
    ('A customer with a DIS','DIS customer asks for plug wires, a coil, a crank sensor and a pick-up coil'),
    ('The pick-up coil.','Question the pick-up coil. It lives inside a distributor'),
    ('The crank sensor does','The crank sensor does that job now'),
    ('Same idea','Same idea: no cap and rotor for a coil-on-plug car')]),
  (28,29,'Spark plugs',[
    ('Specified by','Specified by thread diameter, reach, heat range, electrode material'),
    ('Copper, platinum','Copper, platinum, double platinum, iridium'),
    ('A hot plug','Hot plug: runs hotter, resists fouling'),
    ('A cold plug','Cold plug: sheds heat faster, resists pre-ignition'),
    ('Gap to the vehicle',"Gap to spec. Don't aggressively re-gap fine-wire platinum or iridium"),
    ('Most modern plugs','Resistor plugs and wires suppress radio noise')]),
  (30,31,'Plug wires',[
    ('High resistance fiber cores','The EXCEPT answer: high resistance fiber cores'),
    ('A quality wire has','Quality wire: low resistance spiral core, good insulation, heat resistant boots, corrosion resistant terminals'),
    ('Related sales on plugs','Related sales on plugs: wire set, boot grease, anti-seize, coils')]),
  (32,33,'Exhaust system',[
    ('Exhaust manifold, head pipe','Manifold, head pipe, flex pipe, converter, O2 sensors, resonator, muffler, tailpipe'),
    ("It's a federally regulated",'The catalytic converter is a federally regulated emissions part'),
    ('CARB-compliant units','CARB-compliant converters are required in California and states that follow it'),
    ('the converter carries','Federal emissions warranty: generally 8 years or 80,000 miles'),
    ('And never replace','Find out why the converter failed before replacing it')]),
  (34,35,'The hanger question',[
    ('A customer wants every','Customer wants every component and every rubber hanger in the illustration'),
    ('You count the callouts','Count the callouts on the drawing'),
    ('Every place a hanger','Every place a hanger is drawn is one you sell, even with one shared part number'),
    ('Count the picture','Count the picture, not the table')]),
  (36,37,'Emissions: four systems',[
    ('PCV, EGR, EVAP','PCV, EGR, EVAP, and the oxygen sensors'),
    ('PCV vents','PCV vents crankcase blow-by back into the intake'),
    ('The valve and the fresh-air','Service parts: the valve and the fresh-air breather hose'),
    ('PCV must use',"Use PCV-rated hose. Heater hose isn't oil resistant and will swell and fail")]),
  (38,39,'EGR',[
    ('Exhaust gas recirculation','Exhaust gas recirculation'),
    ('the EGR valve is normally','The valve normally mounts on the intake manifold'),
    ('Its job is to meter','Meters a little exhaust into the intake charge: lower combustion temperature, less NOx'),
    ('People hear exhaust','Trap answer: exhaust manifold')]),
  (40,41,'EVAP',[
    ('Captures fuel tank','Captures fuel tank vapors in a charcoal canister and purges them into the engine'),
    ('The most common failure','Most common failure: a loose or bad gas cap'),
    ('After that','After that, the purge and vent solenoids'),
    ('If a customer has','EVAP code: the gas cap is the first thing to sell')]),
  (42,43,'Oxygen sensors',[
    ('Upstream sensor','Upstream, before the converter: fuel trim feedback'),
    ('Downstream sensor','Downstream, after the converter: monitors converter efficiency'),
    ('Air injection','Air injection pumps air into the exhaust to help the converter')]),
  (44,45,'Modules and sensors',[
    ('Specialist A says powertrain',"A: control modules should be programmed before they're stocked"),
    ('False.',"False. They're programmed to the vehicle at installation"),
    ('Specialist B says some','B: some throttle position sensors must be calibrated after installation'),
    ('True. B only','True. The answer is B only')]),
 ],
 section_cards=[(46,'Practice questions','Asked the way the test asks them. Answer before Ava does.')],
 practice=[
  (47,"A customer's engine never","A customer's engine never reaches operating temperature and the heater blows lukewarm. Which part is most likely at fault?",
      ['Radiator cap','Thermostat','Water pump','Heater core'],'Thermostat, stuck open','Coolant circulates constantly, so the engine never warms up.'),
  (49,'Specialist A says a radiator','Specialist A says a radiator pressure cap raises the boiling point of the coolant. Specialist B says a cap with too low a pressure rating can cause overheating. Who is right?',
      [],'Both A and B','About 3°F per psi, so a low-rated cap lets the coolant boil sooner.'),
  (51,'All of these are related sales','All of these are related sales with a timing belt EXCEPT:',
      ['Water pump','Tensioner','Idler pulley','Oil pump'],'Oil pump',"The water pump, tensioner and idlers live behind the belt. The oil pump doesn't."),
  (53,'A customer with a carbureted',"A customer with a carbureted pickup wants to replace a cracked fuel line with heater hose because it's the same size. What do you tell them?",
      [],'No. Only fuel-rated hose',"Heater hose isn't fuel resistant and will fail. Fuel injection needs the high-pressure injection hose."),
  (55,'A customer with a coil-on-plug',"A customer with a coil-on-plug engine asks for a set of plug wires. What's your response?",
      [],"That engine doesn't use plug wires",'Each coil sits directly on its plug. A misfire probably needs a coil or plugs.'),
  (57,'A check engine light',"A check engine light with an evaporative system code. What's the first part to check and sell?",
      [],'The gas cap','A loose or bad cap is the most common EVAP failure.'),
  (59,'Which sensor does the computer','Which oxygen sensor does the computer use for fuel trim: upstream or downstream?',
      [],'Upstream, before the converter','The downstream sensor just watches the converter.'),
 ],
 quick=(62,89), quick_fix={},
 outro=(90,'Next episode: Rolling parts',[(None,90,'Clutch, automatic transmission, driveline, brakes, suspension'),('Twelve more',91,'Twelve more questions')]),
)

EP4 = dict(
 slug='ep4-rolling-parts', num=4, title='Rolling parts',
 sub='Clutch, automatic, driveline, brakes, suspension',
 sections=[(0,'Vehicle systems, part 2',''),(2,'Manual transmission','2 questions'),(8,'Automatic transmission','2 questions'),
           (12,'Drive train','2 questions'),(18,'Brakes','3 questions'),(34,'Suspension, steering and wheels','3 questions'),
           (42,'Practice questions',''),(64,'Quick-fire review',''),(92,'Up next','')],
 teach=[
  (1,1,'Twelve questions in this episode',[
    ('Manual two','Manual transmission: 2'),('automatic two','Automatic transmission: 2'),('drive train two','Drive train: 2'),
    ('brakes three','Brakes: 3'),('suspension and steering three','Suspension, steering and wheels: 3'),
    ('And brakes is the one','Brakes has the most rules to memorize')]),
  (2,3,'Manual transmission and the clutch',[
    ('Clutch disc, pressure plate','Disc, pressure plate, release bearing, pilot bearing or bushing, flywheel, fork'),
    ('on hydraulic systems','Hydraulic systems add a master and slave cylinder'),
    ('A clutch kit normally','Clutch kit: disc, pressure plate, release bearing'),
    ('The pilot bearing and an alignment','Related sales: pilot bearing, alignment tool, flywheel resurface or replacement')]),
  (4,5,'Which bearing contacts the pressure plate?',[
    ('The release bearing','The release bearing, also called the throwout bearing'),
    ('It rides on','The fork pushes it into the pressure plate fingers to release the clutch'),
    ('The pilot bearing is the trap','Trap answer: the pilot bearing'),
    ('It sits in the end','The pilot bearing sits in the end of the crankshaft and supports the input shaft tip')]),
  (6,7,'Gear oil',[
    ('Rated by API','Rated by API GL number'),
    ('GL-5 has high-sulfur','GL-5 extreme pressure additives can attack brass and bronze synchronizers'),
    ('So when the manufacturer','Manufacturer calls for GL-4: sell GL-4'),
    ('Never substitute upward','Never substitute upward without checking')]),
  (8,9,'Automatic transmission',[
    ('Torque converter, flexplate','Torque converter, flexplate, valve body, pump, bands and clutches'),
    ('filter and pan gasket','Filter and pan gasket, cooler and cooler lines'),
    ('The illustration question','The illustration question is usually the filter'),
    ("It's a flat",'Flat and pan-shaped, with a pickup tube and a few holes')]),
  (10,11,'Transmission fluid',[
    ('Not universal','ATF is not universal'),
    ('Dexron and Mercon','Dexron and Mercon, Ford Type F, Chrysler ATF+4, CVT fluid: all chemically different'),
    ('CVT fluid and conventional','CVT fluid and conventional ATF are not interchangeable'),
    ('Wrong fluid in a CVT','The wrong fluid destroys a CVT'),
    ('The standard service sale','Service sale: filter kit with pan gasket, the right fluid, RTV where specified')]),
  (12,13,'Drive train',[
    ('Driveshaft, universal','Driveshaft, U-joints, center support bearing, slip yoke'),
    ('CV axles with','CV axles with inner and outer joints and boots'),
    ('The differential with','Differential: ring and pinion, carrier, axle shafts'),
    ('Transfer case','Transfer case on four wheel drive')]),
  (14,15,'The center support bearing question',[
    ('A center support bearing holds','Holds up the middle of a two-piece driveshaft'),
    ('To replace it','The driveshaft comes out to replace it'),
    ('So the related sale','Related sale: U-joints'),
    ('Not the transmission seal','Not the transmission seal, the differential cover gasket, or a CV axle')]),
  (16,17,'CV axles and differentials',[
    ('A torn CV boot','A torn boot is the number one reason a CV axle gets replaced'),
    ('Boot kits are','Caught early, a boot kit is the related sale'),
    ('Limited-slip differentials','Limited slip needs a friction modifier additive or it chatters in turns'),
    ('U-joints are sized','U-joints are sized by cap diameter and snap-ring style'),
    ('Related sales on a differential','Differential job: gear oil, RTV or a cover gasket, axle seals')]),
  (18,19,'Brakes: the parts',[
    ('Master cylinder','Master cylinder, vacuum booster or hydro-boost, lines and hoses'),
    ('proportioning or combination','Proportioning or combination valve, calipers, wheel cylinders'),
    ('pads, shoes','Pads, shoes, rotors, drums, hardware and spring kits'),
    ('the ABS module','ABS module and wheel speed sensors')]),
  (20,21,'Friction material',[
    ('Organic, sometimes','Organic (NAO): quiet, easy on rotors, wears faster'),
    ('Semi-metallic','Semi-metallic: handles heat and heavy loads, noisier, harder on rotors'),
    ('Ceramic is quiet','Ceramic: quiet, low dust. The premium upsell for a daily driver'),
    ('Always sell pads','Always sell pads in axle sets')]),
  (22,23,'Brake fluid: DOT 3 and DOT 4',[
    ('DOT 3 and DOT 4 are','Glycol-based and hygroscopic'),
    ('That means they absorb','They absorb moisture, and moisture lowers the boiling point'),
    ("That's why the container",'Keep the container sealed. Never reuse an open bottle'),
    ('DOT 4 has a higher','DOT 4 has a higher boiling point than DOT 3'),
    ('Glycol fluid strips','Glycol fluid strips paint')]),
  (24,25,'DOT 5 and DOT 5.1',[
    ('DOT 5 is silicone','DOT 5 is silicone'),
    ('It is not compatible','Not compatible with DOT 3 or 4. Not used in most ABS vehicles'),
    ('DOT 5.1 is glycol','DOT 5.1 is glycol-based and compatible with 3 and 4'),
    ('If a question wants','The odd one out is DOT 5, not 5.1')]),
  (26,27,'Lines and fittings',[
    ('Steel brake line uses','Steel brake line: double flare (SAE) or ISO bubble flare'),
    ('Compression fittings must never','Compression fittings must never be used on a brake line')]),
  (28,29,'Caliper lubricant',[
    ('Silicone brake grease','Silicone brake grease, a high-temp brake lubricant'),
    ('Not dielectric',"Not dielectric compound. That's for electrical connectors"),
    ('Not extreme pressure','Not extreme pressure gear grease'),
    ('Not anti-seize','Not anti-seize on a slide pin')]),
  (30,31,'Drum brake parts',[
    ('The adjuster lever is','Adjuster lever: ratchets the star wheel to take up lining wear'),
    ('The parking brake lever','Parking brake lever: the cable pulls it to push the shoes out'),
    ('The equalizer','Equalizer: balances cable tension between the two rear wheels'),
    ('The cable guide','Cable guide: routes the cable around the shoe'),
    ('If the drawing shows','A lever with a pivot and a pawl end on the star wheel is the adjuster lever')]),
  (32,33,'Related sales on a brake job',[
    ('Hardware kit','Hardware kit, caliper bracket bolts, slide pin grease'),
    ('brake cleaner','Brake cleaner, fluid, rotors, a bleeder wrench'),
    ('And pads in axle sets','Pads in axle sets')]),
  (34,35,'Suspension and steering parts',[
    ('Struts, which carry','Struts carry the spring and locate the wheel on a MacPherson design'),
    ('Shocks.','Shocks, coil and leaf springs'),
    ('Upper and lower control','Control arms, ball joints, bushings, sway bar and end links'),
    ('Inner and outer tie rod','Inner and outer tie rod ends. Idler and pitman arms on parallelogram steering'),
    ('Rack and pinion','Rack and pinion, steering gearbox, power steering pump'),
    ('Wheel bearings','Wheel bearings and hub assemblies')]),
  (36,37,'Illustration: the lower control arm bushing',[
    ('They show an exploded','An exploded strut suspension with lettered parts'),
    ('Find the lower control arm','Find the lower control arm: the bottom arm from the frame to the knuckle'),
    ('The bushings are','The bushings are the rubber sleeves where it bolts to the frame'),
    ('Not the strut mount','Not the strut mount, the sway bar link, or the ball joint')]),
  (38,39,'The alignment rule',[
    ('Replacing struts','Struts, or any part that changes geometry, require an alignment'),
    ('Along with strut mounts','Also strut mounts and bearing plates, included in a loaded quick-strut'),
    ('Camber is','Camber: inward or outward tilt, seen from the front'),
    ('Caster is','Caster: forward or rearward tilt of the steering axis, seen from the side'),
    ('Toe is whether','Toe: wheels pointing in or out, seen from above'),
    ('And toe wear','Toe is the most common cause of rapid, feathered tire wear')]),
  (40,41,'Wheels',[
    ('Specified by diameter','Diameter, width, bolt pattern, offset, backspacing, center bore'),
    ('Bolt pattern is','Bolt pattern: lugs × bolt circle, like 5 × 114.3'),
    ('Offset is the distance','Offset: mounting face to wheel centerline. Positive pushes the wheel inboard'),
    ('Lug nuts have to','Lug nut seat: conical, ball, or flat with a washer. Torque in a star pattern'),
    ('TPMS sensors','TPMS sensors need a service kit and usually a relearn')]),
 ],
 section_cards=[(42,'Practice questions','Asked the way the test asks them. Answer before Ava does.')],
 practice=[
  (43,'A customer is buying a clutch kit','A customer is buying a clutch kit. Specialist A says the kit normally includes the disc, pressure plate and release bearing. Specialist B says the pilot bearing is normally included in the kit. Who is right?',
      [],'A only','The pilot bearing is a related sale, along with the alignment tool and the flywheel.'),
  (45,"A customer's manual transmission calls","A manual transmission calls for GL-4 and only GL-5 is on the shelf. Specialist A says GL-5 is a higher rating so it's fine. Specialist B says GL-5's additives can damage brass synchronizers. Who is right?",
      [],'B only',"You don't substitute up on gear oil. Order the GL-4."),
  (47,'A customer wants transmission fluid','A customer wants fluid for a continuously variable transmission and says any Dexron will do. What do you tell them?',
      [],'No. Sell the specified CVT fluid','Regular ATF will destroy a CVT.'),
  (49,'A customer says their front-wheel-drive','A customer says their front-wheel-drive car clicks when turning. What are they most likely going to need?',
      [],'A CV axle','Almost always a torn boot that let the grease out. Caught early, a boot kit saves the joint.'),
  (51,'A customer refilled','A customer refilled their limited-slip rear end and now it chatters in turns. What did they forget?',
      [],'The friction modifier additive',''),
  (53,'All of these brake fluids','All of these brake fluids are glycol-based and compatible with each other EXCEPT:',
      ['DOT 3','DOT 4','DOT 5','DOT 5.1'],'DOT 5',"It's silicone. DOT 5.1 sounds like the odd one out but isn't."),
  (55,'A customer wants to repair',"A customer wants to repair a leaking steel brake line with a compression fitting from the plumbing aisle. What's your answer?",
      [],'Never on a brake line','Use a proper double flare or ISO flare union, or replace the section of line.'),
  (57,'A customer is buying ceramic',"A customer buying ceramic pads for a daily driver asks for two pads for just the side that's worn. What do you do?",
      [],'Sell the axle set','Pads go on both sides of the same axle, or the car pulls and wears unevenly.'),
  (59,'A customer is replacing both',"A customer is replacing both front struts. What's the related sale you can't skip?",
      [],'An alignment','Anything that changes suspension geometry needs one. Also strut mounts, or the loaded assembly.'),
  (61,"A customer's tires show","A customer's tires show rapid wear with a feathered edge across the tread. Which alignment angle is the usual cause?",
      [],'Toe',''),
 ],
 quick=(64,91), quick_fix={},
 outro=(92,'Last episode next',[(None,92,'HVAC, electrical, batteries, and the miscellaneous category'),('Fasteners, fittings',93,'Fasteners, fittings, hose and belts: the easy points')]),
)

EP5 = dict(
 slug='ep5-wires-cold-air-and-the-rest', num=5, title='Wires, cold air and the rest',
 sub='HVAC, electrical, batteries, and the parts nobody studies',
 sections=[(0,'Vehicle systems, part 3',''),(2,'HVAC','3 questions'),(10,'Electrical and electronic','3 questions'),
           (18,'Battery, charging and starting','3 questions'),(30,'Miscellaneous','3 questions'),
           (42,'The final week',''),(46,'Quick-fire review',''),(72,'Wrap up','')],
 teach=[
  (1,1,'Twelve questions in this episode',[
    ('HVAC three','HVAC: 3'),('electrical three','Electrical and electronic: 3'),
    ('battery charging and starting three','Battery, charging and starting: 3'),('and miscellaneous three','Miscellaneous: 3'),
    ('Miscellaneous is fasteners','Miscellaneous is fasteners, fittings, hose, belts and body supplies'),
    ("It's worth exactly",'Worth exactly as many questions as brakes')]),
  (2,3,'HVAC: two system designs',[
    ('Compressor and clutch','Compressor and clutch, condenser, evaporator, expansion device, drier'),
    ('An orifice tube system uses','Orifice tube system: accumulator, on the low side after the evaporator'),
    ('A thermal expansion valve','Expansion valve (TXV) system: receiver-drier, on the high side'),
    ('That pairing','That pairing is a guaranteed catalog question')]),
  (4,5,'Refrigerants',[
    ('R-12 is obsolete','R-12: obsolete'),
    ('R-134a is most',"R-134a: most of what's on the road"),
    ('R-1234yf','R-1234yf: newer vehicles'),
    ('They are not interchangeable','Not interchangeable. Each uses different fittings'),
    ('And restrictions on who','Purchase restrictions come from the EPA')]),
  (6,7,'Compressor oil',[
    ('PAG oil in most','PAG oil: most R-134a systems'),
    ('Mineral oil','Mineral oil: R-12'),
    ('And POE oil','POE oil: hybrid and electric vehicle compressors'),
    ('because PAG conducts','PAG conducts electricity and can cause a high-voltage fault')]),
  (8,9,'Related sales on a compressor',[
    ('New accumulator','New accumulator or receiver-drier'),
    ('new orifice tube','New orifice tube or expansion valve'),
    ('and a system flush','A system flush'),
    ('The drier gets replaced','Replace the drier any time the system is opened. The desiccant saturates'),
    ('Then O-rings','Then O-rings, refrigerant oil, and a cabin air filter')]),
  (10,11,'Electrical: fuses',[
    ('Fuses, fusible links','Fuses, fusible links, circuit breakers, relays, switches, connectors, grounds, modules'),
    ('ATO and ATC blade','Fuse types: ATO and ATC blade, mini, low-profile mini, maxi, cartridge'),
    ('A fuse protects the wiring','A fuse protects the wiring, not the device. Never go up in amp rating'),
    ('And a fuse element','A fuse blows when a current-carrying wire shorts to ground'),
    ("Not when there's a break",'Not from a break in the wiring. Not from high resistance')]),
  (12,13,'Wire gauge',[
    ('Wire gauge runs backwards','Wire gauge runs backwards'),
    ('A lower AWG','A lower AWG number is a bigger wire'),
    ('Ten gauge','10 gauge is much heavier than 18 gauge'),
    ('Longer runs','Longer runs and higher current need heavier wire')]),
  (14,15,'Bulbs',[
    ('An eleven fifty-seven','1157: dual filament, park and brake'),
    ('An eleven fifty-six','1156: single filament'),
    ('A one ninety-four','194: small wedge bulb'),
    ('Composite headlamps','Composite headlamps use a capsule like 9006 or H11. A sealed beam is one piece'),
    ('Halogen capsules',"Don't touch halogen glass. Skin oil creates a hot spot")]),
  (16,17,'The point-of-sale rule',[
    ('Electronic modules','Electronic modules and sensors are typically non-returnable once installed'),
    ('Tell the customer','Tell the customer before they pay')]),
  (18,19,'Battery ratings',[
    ('CCA, cold cranking','CCA: amps for 30 seconds at 0°F, holding at least 7.2 volts'),
    ('CA or MCA','CA or MCA: the same test at 32°F. Always a bigger number'),
    ('Reserve capacity','Reserve capacity: minutes at a 25 amp load before dropping to 10.5 volts')]),
  (20,21,'Group size',[
    ('Group size is physical','Group size is physical: case dimensions, terminal type, terminal location'),
    ('Never substitute a group',"Never substitute a group that doesn't fit the tray or reverses the posts"),
    ('And never sell','Never sell less CCA than the OE spec')]),
  (22,23,'Voltage numbers',[
    ('A fully charged','12.6 volts: fully charged, open circuit'),
    ('Twelve point four','12.4 is about 75%.   12.2 is 50%.   12.0 is 25%'),
    ('Specific gravity','Specific gravity at full charge: about 1.265'),
    ('A load test applies','Load test: half the CCA for 15 seconds, staying above 9.6 volts at 70°F'),
    ('And you charge','Charge a battery before you load test it')]),
  (24,25,'AGM batteries',[
    ('AGM batteries need','AGM needs an AGM-compatible charger'),
    ("They're standard",'Standard on most start-stop vehicles'),
    ('an AGM-equipped car',"An AGM car gets an AGM replacement. Don't downgrade")]),
  (26,27,'Two Specialist A and B questions',[
    ('A missing battery hold-down','A missing hold-down could damage the battery: true. Vibration kills batteries'),
    ('A faulty voltage regulator','A faulty voltage regulator could cause a battery to fail: also true'),
    ('Both. Second','Answer: both A and B'),
    ('FIFO keeps','FIFO keeps battery stock fresh, and checking voltage at the sale cuts returns: both')]),
  (28,29,'Charging and starting',[
    ('Charging output','Charging output: 13.5 to 14.5 volts at idle'),
    ('Alternators are specified','Alternators: amp output, pulley type, mounting. Clutch (OAD) pulleys are common'),
    ('Starters are specified','Starters: rotation, tooth count, mounting'),
    ('Both are common reman','Both are common reman core items'),
    ('Related sales, terminals','Related sales: terminals, cables, protector washers, terminal cleaner, hold-down'),
    ('On hybrids and EVs','Hybrid and EV high-voltage cable is orange. Not a DIY item')]),
  (30,31,'Fastener grades',[
    ('No marks is','No marks: grade 2'),
    ('Three lines is','Three lines: grade 5'),
    ('Six lines is','Six lines: grade 8'),
    ('Metric bolts are stamped','Metric bolts are stamped 8.8, 10.9, 12.9. Higher is stronger'),
    ('Never substitute a lower','Never substitute a lower grade into a critical application')]),
  (32,33,'Fastener callouts',[
    ('SAE is diameter','SAE: diameter, threads per inch, length'),
    ('Three-eighths sixteen','3/8-16 × 1 is 3/8 inch diameter, 16 threads per inch (coarse), 1 inch long'),
    ('Metric is diameter','Metric: diameter, pitch, length'),
    ('M ten by','M10-1.5 × 30 is 10 mm diameter with 1.5 mm between threads'),
    ('Metric pitch is the distance','Metric: a smaller pitch is finer. SAE: more threads per inch is finer'),
    ('And SAE and metric','SAE and metric are never interchangeable')]),
  (34,35,'Fittings',[
    ('NPT is tapered','NPT: tapered pipe thread. Seals on the threads, so it needs sealant'),
    ('Inverted flare','Inverted, double and ISO bubble flare: brake and fuel lines. Seal on the flare'),
    ('AN or JIC','AN or JIC: 37 degree flare'),
    ('Compression fittings are','Compression fittings: low pressure only. Never on brakes')]),
  (36,37,'Hose',[
    ('Hose is sized by','Hose is sized by inside diameter'),
    ('If a drawing shows','3/4 inch outside with 1/8 inch walls is a 1/2 inch hose'),
    ('And hose is matched','Hose is matched to the fluid'),
    ('Heater hose for coolant','Heater, fuel, vacuum, PCV, transmission cooler, power steering'),
    ('They are not cross','Not cross-substitutable. The cheap substitute is the wrong answer')]),
  (38,39,'Belts',[
    ('A V-belt is','V-belt: measured by effective outside length, rides on the pulley side walls'),
    ('A serpentine belt is','Serpentine belt: specified by rib count and length'),
    ('Six K eight','6K885 is 6 ribs, 88.5 inches'),
    ('A worn serpentine','Wear is judged by rib material loss with a gauge, not by cracks'),
    ('Related sales, the tensioner','Related sales: tensioner, idler pulley, any noisy belt-driven accessory')]),
  (40,41,'Body and refinish',[
    ('Primer, sealer','Primer, sealer, base coat, clear coat, reducer, hardener'),
    ('body filler','Body filler, glazing putty, sandpaper, masking, respirators'),
    ('Paint chemicals','Paint chemicals have a shelf life. New stock goes behind old'),
    ('VOC rules','VOC rules limit what can be sold in some regions')]),
  (42,43,'Your final week',[
    ('One, go through',"1. Go through the official ASE task list and mark what you couldn't explain"),
    ('Two, take','2. Take the official ASE practice test and the free demo'),
    ('Three, drill','3. Drill the math by hand. No calculator in the room'),
    ('Four, memorize','4. Memorize the short lists'),
    ('Five, stop','5. Stop changing answers')]),
  (44,45,'Test day',[
    ('Bring your admission','Bring your admission ticket and an unexpired government photo ID'),
    ('Everything else','Everything else goes in the locker, including your phone'),
    ('Get there early','Get there early. Late arrivals can be turned away and lose the fee'),
    ('Answer every question','Answer every question. Flag the hard ones and come back'),
    ("And don't second-guess","Don't second-guess yourself without a reason")]),
 ],
 section_cards=[], practice=[],
 quick=(46,71),
 quick_fix={59:'0°F, 30 seconds, 7.2 volts',63:'12.6 volts',71:'6 ribs, 88.5 inches',70:'6K885'},
 outro=(72,"That's the whole blueprint",[(None,72,'Five episodes, 75 scored questions'),('Go listen to the one',73,'Replay the episode you scored lowest on'),('Then go take the test',73,'Then go take the test')]),
)
EPISODES=[EP3,EP4,EP5]
# Episodes 1 and 2 are in their own files, in the same shape as the ones above.
for _m,_n in (('content_ep2','EP2'),('content_ep1','EP1')):
    try: EPISODES.insert(0,getattr(__import__(_m),_n))
    except ModuleNotFoundError as e:
        if e.name!=_m: raise
