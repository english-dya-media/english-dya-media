"""plan.py : the 267 posts of 4 Feb - 3 May 2027.  day k (0..88): date = 4 Feb + k, Short 50+k at 09:00, clip 41+k at 11:00, figure FIG[k] at its time (14:00-19:59).
python3 plan.py            whole table          python3 plan.py s 50 60   Shorts 50-60 with their notes      c / f = the same for clips / figures"""
import datetime as D, random, sys, json
D0 = D.date(2027, 2, 4)
SHORT = '''relative_density|Loose or dense?|Is this sand loose or dense? Dr = (emax-e)/(emax-emin): .85 .50 .64 -> 60 %
artesian_well|Water rises by itself|Why does water rise out of this well with no pump? confined aquifer fed higher up; 6 m above ground = 59 kPa
set_per_blow|Reading the hammer|How does a hammer tell you a pile is deep enough? energy W.h = resistance x set; 40 kJ, set 10 mm...
angle_of_repose|The slope of a sand pile|Why do sand piles always have the same slope? phi loose = 33; h=3 m -> r = 4.6 m, volume
flooded_footing|Water under a footing|Why does a flooded foundation lose half its strength? 0.5 gamma' B Ngamma, gamma 18 -> 8.2...
cbr|CBR|How strong must the ground under a road be? 13.2 kN at 2.5 mm = 100 %; reading 0.8 kN -> 6 %
water_over_100|More water than soil|Can soil hold more water than soil? w = Mw/Ms; peat 500 %, sand 20 %
slab_on_plane|When does a rock slab slide?|dry joint: tilt > phi; water behind: example F
wave_stiffness|Ask a wave|How stiff is the ground? G = rho Vs^2: 100 m/s -> 18 MPa; 300 -> 180; 1000 -> 2300
compression_index|How much will this clay settle?|s = H Cc/(1+e0) log10((s0+ds)/s0)
silo_effect|The silo effect|Why doesn't the bottom of a silo feel all the grain? Janssen 1895
pile_setup|Piles that get stronger|Why is a pile stronger a week after driving? pore pressure drains
dam_uplift|Water lifts a dam|Why can water lift a concrete dam? weight 24, uplift triangle, drains cut it
thin_layers|Thin layers|Why is fill placed in thin layers? roller effect fades with depth; 30 cm
site_period|The rhythm of the ground|T = 4H/Vs: 20 m at 200 m/s -> 0.4 s; building n storeys about n/10 s
fourth_power|One truck, how many cars?|fourth power of axle load: (10 t/0.5 t)^4 = 160,000 (AASHO 1958-60)
stokes|Too small to sieve|How do you sieve grains too small to sieve? Stokes: 0.02 mm falls 0.36 mm/s; 0.002 -> 0.0036
toppling_block|Slide or topple?|b/h < tan alpha
coulomb_wedge|The worst wedge|Which wedge pushes hardest? try 50/60/70 deg
activity|Clay with a temper|Same clay content, different swelling: A = PI / clay %: kaolinite .4, illite .9, smectite > 4 (Skempton 1953)
loess|One burst pipe|collapse of loess
rebound_hammer|A hammer for rock|Schmidt rebound
footing_near_slope|A house near the edge|Why must a footing stay back from the edge?
seepage_force|The push of water|j = i gammaw: i = .8 -> 7.8 kN/m3
volume_loss|The ground a tunnel steals|VL 1 % of 28.3 m2; smax = V/(2.5 i)
frost_depth|How deep does frost go?|foundation below frost line, snow keeps warm
n60|Same ground, two numbers|SPT energy: N60 = N ER/60
screw_torque|Read the torque|screw pile Q = Kt T
elastic_settlement|Sand settles at once|s = qB(1-nu2)I/E
fresh_under_island|Fresh water under an island|Ghyben-Herzberg 40:1
hole_in_rock|Three times the stress|Kirsch: 3 sigma at the wall of a hole
base_key|The key under a wall|passive in front of a key
five_minute_strength|Strength in five minutes|unconfined compression: cu = qu/2, area corrected
lime|Why lime dries wet clay|water bound + heat + ion exchange
pseudo_static|A slope in an earthquake|k = 0.2 as a sideways weight: F drops
slurry_trench|Liquid holds the trench|slurry 11 kN/m3 vs water + soil
new_neighbour|The new neighbour|stress of a new building under the old one -> tilt
piled_raft|Who carries the tower?|raft + piles share
point_load|Strength in your hand|Is50 x 22 ~ UCS
will_it_liquefy|Will this sand liquefy?|CSR = .65 a/g sv/sv' rd vs CRR
hourglass|Why does an hourglass run evenly?|arching, flow ~ D^2.5 (Beverloo) not height
pile_load_test|Reading a pile load test|load-settlement, 10 % of diameter
geotextile|A sheet under the road|separation of gravel and mud
runout|How far can a landslide run?|H/L, Heim 1932; big ones run further
clay_metre|One metre of clay|time for water through 1 m liner: 1e-9 m/s, i=1.3, n=.4 ~ 10 years
roof_bolts|How many bolts hold this roof?|loose slab weight / bolt capacity
hundred_kpa|What does 100 kPa feel like?|10 t on a square metre: 5 cars, 10 m water, high heel
falling_head|Timing water through clay|falling head test
dispersive_clay|Clay that dissolves|crumb test, sodium clay, gypsum
sand_cone|A jar of sand|sand cone: density in the field, 95 %
deep_stress|1,000 metres down|27 MPa; hand-size = tonnes
bulking|The bag that lies|Why does damp sand take more room than dry sand? bulking up to about 25-30 % at 5 % water, gone when flooded
short_long_pile|Turn or bend?|short pile rotates, long pile bends (Broms 1964)
sideways_water|Water prefers sideways|kh vs kv in layered soil
earthquake_wall|Soil in an earthquake|Mononobe-Okabe: Ka .33 -> .47 for kh .2
small_strain|Stiff when it barely moves|G/Gmax curve
radius_of_influence|How far does a pump reach?|Sichardt R = 3000 s sqrt k
mixed_sizes|Why engineers like mixed sizes|Cu, void filling
pile_echo|The echo of a pile|t = 2L/c, c = 4000: 6 ms -> 12 m
saturation|When is soil full?|S = w Gs / e
strut_load|Why struts carry extra|Peck envelope .65 Ka gamma H
long_strips|Why longer strips hold|reinforced soil pullout beyond the wedge
magnitude|One step, 32 times|energy 10^1.5
soil_plug|Does an open pile fill up?|plug
big_rock|Why a big rock is weaker|scale effect Hoek-Brown (50/d)^.18
pit_inflow|How much must the pumps lift?|Q radial flow to a pit
toe_berm|A heap at the toe|toe weight raises F
rigid_footing|Where does a footing press hardest?|contact pressure on clay/sand
strength_gain|Clay that gets stronger|cu = .22 s'v staged fill
rock_rating|Add up the points|RMR
arching|Why doesn't all the soil sit on the pipe?|Terzaghi trapdoor / Marston
characteristic_value|Which number do you use?|cautious estimate
tie_down|Hold the basement down|tension piles
wall_embedment|How deep must the wall go?|cantilever sheet pile
machine_foundation|Why does the whole hall shake?|frequency ratio
friction_ratio|How a cone tells sand from clay|Rf = fs/qc
pumping_test|One pump, a whole field|Thiem: k from two observation wells
borehole_depth|How deep should you drill?|to 10-20 % stress; 2-3 B
rough_joints|Rough joints hold more|Patton: phi + i
toe_drain|Why is the back of the dam wet?|toe drain pulls the seepage line down
stand_up_time|How long will it stand?|Bieniawski/Lauffer: span and rock class
pore_pressure_ratio|How much does water take?|ru
small_roller|Keep the big roller away|compaction pressure behind walls
hard_crust|The crust|tractor vs crane on soft clay with crust
end_of_settlement|When is it over?|Asaoka plot
sample_disturbance|Never quite the same|tube thickness, area ratio
hammer_vibration|How far does a hammer reach?|ppv with distance
gabion|How heavy is a cage of stones?|gabion wall sliding
weightless_building|A building that weighs nothing|10 storeys = 100 kPa = 5.5 m soil removed'''.split('\n')
CLIP = '''permafrost_house|Houses on legs
landfill_liner|What keeps a landfill from leaking?
jet_grouting|Can water build a column?
rock_wedge|Why did this block slide out?
raft|One foundation for the whole building
vacuum_consolidation|Can air squeeze clay?
coastal_cliff|Why does the cliff move back?
secant_wall|A wall made of circles
base_isolation|A building on rubber
tailings_dam|A dam made of mine waste
ground_freezing|Can you freeze the ground?
bridge_bump|Why is there a bump at the bridge?
triaxial_test|How do you squeeze soil until it breaks?
quay_wall|What holds a harbour wall?
geogrid_road|Can a net carry a truck?
sprayed_tunnel|A tunnel in one-metre steps
leaning_trees|Why do these trees bend?
driven_pile|What happens when you hammer a pile?
breakwater|How do stones stop the sea?
drilling_core|What does a borehole bring up?
underpinning|Digging under a standing house
mine_subsidence|The old mine under the village
road_layers|What is under the asphalt?
suction_bucket|A foundation that sucks itself in
landslide_dam|When a slope blocks a river
diaphragm_wall|A wall built in mud
gravity_dam|Can water lift a dam?
roller_layers|Why do rollers go back and forth?
pipeline_fault|How does a pipeline cross a fault?
waste_repository|Storing waste for 100,000 years
twin_tunnels|Two tunnels, one ground
releveling|Can you lift a sinking house?
beach_nourishment|Why pump sand onto a beach?
spt_sampler|Counting the blows
deep_mixing|Mixing cement into mud
dam_overtopping|What if water flows over a dam?
energy_piles|Piles that heat a building
soldier_piles|Steel posts and wooden boards
toppling|When rock falls forward
cut_and_cover|A metro under your street
land_reclamation|How do you make new land?
screw_piles|A foundation you screw in
culvert_washout|Why did the road wash away?
crane_platform|Why do cranes tip over?
pressuremeter|A balloon in a borehole
rock_burst|When a tunnel wall explodes
lateral_spreading|When the riverbank walks away
venice_piles|The forest under Venice
pothole|How is a pothole born?
grout_curtain|The invisible wall under a dam
floating_wind|A turbine that floats
gabions|A wall made of cages
pipe_jacking|Pushing a pipe under a road
silo_failure|The day a silo lay down
water_well|What is at the bottom of a well?
living_slope|Can plants hold a slope?
box_jacking|A bridge under running trains
staged_embankment|Building slowly on mud
slide_tsunami|A wave without an earthquake
uplift_anchors|A basement that wants to float
leaking_pipe|One leak, one hole
arch_dam|A dam that leans on the valley
rail_ballast|Why do railways lie on stones?
hillside_house|A house on a steep hill
ground_source_heat|Heat from the garden
open_caisson|A house that sinks on purpose
shallow_slide|When the skin of the hill slips
wind_turbine|What holds a wind turbine up?
culvert_erosion|The pipe that killed the dam
lime_stabilisation|Baking a road out of clay
squeezing_rock|The tunnel that shrinks
polder|Land below the sea
vibro_compaction|Shaking sand together
loess_collapse|The ground that melts
dry_dock|An empty hole beside the sea
seismic_survey|Listening to the ground
rigid_inclusions|Piles that don't touch
submarine_slide|Slides under the sea
compensation_grouting|Lifting a street while you dig
round_shaft|Why are shafts round?
cantilever_wall|A wall that uses its enemy
rockfill_dam|A dam of stones with a raincoat
carbon_storage|Putting carbon back
reactive_barrier|A filter for dirty groundwater
tremie_concrete|Pouring concrete under water
cross_passage|The door between two tunnels
sand_dam|A river that hides its water
piled_raft_tower|What holds a skyscraper?
moon_soil|Digging on the Moon'''.split('\n')
FIG = '''F51|Piles that hold a slope
F55|Total or effective?
F56|What a borehole can miss
F47|What presses under a footing
F57|The plasticity chart
F58|How the ground moves behind a pit
F59|Aquifers in one section
F60|Reading a grading curve
F61|Choosing a foundation
F62|Four ways to drain a slope
F63|From the ground to the lab
F64|Settlement in three parts
F65|Types of retaining wall
F66|The compaction curve
F67|How stiff at which strain?
F68|Waves of an earthquake
F69|The cone of depression
F70|Four ways rock slopes fail
F71|The consolidation curve
F72|Pile types
F03|Types of landslide movement
F73|Permeability, from gravel to clay
F74|Hazard, exposure, risk
F75|How a pile passes its load on
F76|Improving the ground
F77|Three walls, three pressures
F78|What a flow net shows
F79|Reading a CPT
F80|Six ways a levee fails
F48|The pressure bulb
F81|Rock mass: from intact to broken
F82|How a pit can fail
F83|A filter between two soils
F84|The phase diagram of soil
F85|Tunnel and support: one curve each
F86|Site investigation step by step
F87|Three triaxial tests
F88|What scour takes away
F89|Dam types
F90|Extensometers
F91|Pressure against movement
F92|The neutral plane
F93|Choosing a tunnel machine
F94|Three things frost needs
F01|Anatomy of a landslide
F95|How strong is it? Six strengths
F96|What geosynthetics do
F97|Same rock, same slope, two directions
F98|False alarm, missed alarm
F99|One load, many depths
F100|Ground shaking on three sites
F101|Four ways to inject grout
F102|The e-log p curve
F103|Mesh and boundaries
F104|Sampling often enough
F105|Where the water table really is
F106|The critical state
F107|Swelling potential
F108|Rough or smooth joint
F109|One value from ten tests
F110|Building with neighbours
F111|Drained or undrained?
F22|Drainage as a stabiliser
F112|Temperature in the readings
F113|Two LiDAR surveys, one landslide
F114|Back analysis
F115|Which parameter matters most?
F116|Vibrating wire
F117|Dewatering methods
F118|Angle of the failure plane
F119|Which model for which soil?
F120|Pile groups
F121|Reading a borehole log
F122|Three kinds of seepage control
F123|Where cracks tell the story
F124|Slope angle, height, soil
F125|SPT, CPT or both?
F126|Probability of failure
F127|Consolidation with drains
F128|Rock support menu
F129|How far from a slope?
F130|Water in four places
F131|Reading a settlement plate
F132|Soil names by grain size
F133|Loads on a buried pipe
F134|Base shear of a wall
F135|Stages of a trial pit
F136|The life of an excavation
F137|How deep are they?'''.split('\n')
def day(k): return D0 + D.timedelta(days=k)
def ftime(d): m = random.Random(f'geoworks-times-{d}').randint(14 * 60, 19 * 60 + 59); return f'{m // 60:02d}:{m % 60:02d}'
def off(d): return '+02:00' if d >= D.date(2027, 3, 28) else '+01:00'
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] in 'scf':
        L, b = dict(s=(SHORT, 50), c=(CLIP, 41), f=(FIG, 0))[a[0]]; i, j = int(a[1]), int(a[2]) if len(a) > 2 else int(a[1])
        for n in range(i, j + 1): k = n - b; print(n, day(k), ftime(day(k)) if a[0] == 'f' else '', L[k])
    else:
        print(len(SHORT), len(CLIP), len(FIG), len({q.split('|')[0] for q in FIG}))
        for k in range(89): d = day(k); print(f"{d:%a %d %b} S{50+k} {SHORT[k].split('|')[0]:<22} C{41+k} {CLIP[k].split('|')[0]:<22} {ftime(d)} {FIG[k]}")
