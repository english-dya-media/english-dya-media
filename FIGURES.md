# GeoWorks concept figures: topic pool

One figure a day on the GeoWorks LinkedIn Page, next to the daily Short. The owner's instruction (18 Dec 2026):
**concept figures only, drawn from general knowledge, related to the themes of his research, no software, posted
automatically, every day, topic and time picked at random.** The rules and the daily steps are in `RUNBOOK.md`
("Daily figure"). `python3 studio/lib/pick.py YYYY-MM-DD` draws the topic and the time for a date.

Each entry says what to draw and which standard facts carry it. "Check" means: confirm it with a web search in the
same run before it goes on the figure; if it cannot be confirmed, leave it out. Entries marked "verified" were
confirmed on the date given, but check again whatever you add beyond them.

## Monitoring

### F06 · Monitoring across scales
One slope seen three ways: from orbit (radar satellites: wide area, surface only, days between passes), from the
ground (radar, total station, GNSS: one slope, surface points), and in boreholes (inclinometers, extensometers,
piezometers: one line, but at depth). The point: no single method sees everything. No performance numbers unless checked. Made on 25 Dec 2026.

### F07 · How an inclinometer builds a profile
A grooved casing in a borehole. Tilt θ is measured over each interval of length L; the sideways offset of that
interval is L·sin θ; the offsets are added from the bottom up, and the kink in the summed profile marks the slip surface
(L = the spacing of the probe's wheels, 0.5 m or 2 ft; the bottom is assumed fixed; movement = change since the first
survey; ASTM D6230, TRB E-C129, TRB SR 176: verified 21 Dec 2026). Made on 21 Dec 2026.

### F08 · Manual probe vs in-place chain
Manual: one probe pulled through the casing by a person, a full profile, but only on the days someone visits.
In-place: sensors left in the hole, read automatically, alarms possible, positions fixed at installation.
Generic only: no product, no maker, nothing about any particular device. Made on 25 Dec 2026.

### F13 · Inclinometers must reach stable ground
Two boreholes on the same slide. One stops inside the moving mass and moves with it, so its profile shows nothing.
The other is anchored below the slip surface and shows the step. The profile is relative to the bottom of the casing. Made on 25 Dec 2026.

### F14 · Piezometer types
Open standpipe (simple, but slow to respond in clay: time lag) and sealed electric sensors such as the vibrating-wire
type (fast, automatic). What each reads, and why response time matters on a slope. Check any name or date used. Made on 25 Dec 2026.

### F25 · Accuracy, precision, resolution
The target picture (accurate and precise, precise but biased, scattered), plus resolution as the smallest change an
instrument can show. For watching a trend, repeatability matters more than absolute accuracy. Made on 25 Dec 2026.

### F26 · MEMS tilt sensing
A tiny proof mass on springs feels the part of gravity along its axis: a = g·sin θ, so θ = asin(a / g). Three axes
give the tilt in any direction. The principle only: nothing about any particular sensor or device. Made on 25 Dec 2026.

### F27 · InSAR in one picture
Two radar passes, phase shift Δφ = 4π·d / λ along the line of sight, one fringe = λ / 2 (Sentinel-1: λ = 5.55 cm,
one fringe ≈ 2.8 cm; repeat cycle 12 days per satellite, 6 with two; verified 18 Dec 2026). Made on 18 Dec 2026.

## Landslide behaviour

### F01 · Anatomy of a landslide
Cross-section of a rotational slide with the standard names: crown, main scarp, head, minor scarp, main body,
surface of rupture, foot, toe. Check the names against the international nomenclature (Varnes 1978; IAEG/WP-WLI) first.

### F02 · Landslide velocity classes
The seven-class ladder: extremely rapid > 5 m/s, very rapid > 3 m/min, rapid > 1.8 m/h, moderate > 13 m/month,
slow > 1.6 m/year, very slow > 16 mm/year, extremely slow below that (Cruden & Varnes 1996; verified 18 Dec 2026).
Each class spans a factor of 100. Made on 25 Dec 2026.

### F03 · Types of landslide movement
Fall, topple, slide (rotational and translational), spread, flow: one small sketch each (Varnes 1978; Cruden & Varnes 1996).

### F04 · Three stages of creep
Displacement against time: primary (slowing down), secondary (steady rate), tertiary (speeding up to failure), with
the velocity curve underneath. No numbers. Made on 25 Dec 2026.

### F05 · Inverse velocity forecast
Plot 1 / velocity against time; when a slope accelerates towards failure the points fall towards zero, and the
crossing of the trend with the time axis estimates the failure time. Near failure dv/dt = A·v^α; with α = 2 this is
1/v = A·(t_f − t), a straight line; the plot sags for 1 < α < 2 and bows upwards for α > 2. Only for a slope that keeps
accelerating; the velocity readings are smoothed (1/v magnifies noise) and the line is fitted again with every reading,
because rain or excavation can alter the trend; the slope can fail before 1/v reaches zero (Fukuzono 1985, slope models
under artificial rain, α usually 1.5 to 2.2: say "reported in 1985", the tests are older; Voight 1988, 1989; Rose &
Hungr 2007; Carlà et al. 2017; Intrieri et al. 2019: verified 24 Dec 2026). Made on 24 Dec 2026.

### F16 · Displacement, velocity, acceleration
Three stacked curves for the same slope. Velocity is the slope of the displacement curve, acceleration the slope of
the velocity curve. Why warnings are set on velocity and acceleration rather than on total displacement. Made on 25 Dec 2026.

### F18 · Shallow vs deep-seated landslides
Shallow: a few metres of soil, short intense rain, fast, often turn into debris flows. Deep-seated: tens of metres,
long wet periods and groundwater, slow, active for years. No fixed depth limit (definitions differ). Made on 25 Dec 2026.

### F28 · Causes vs triggers
What prepares a slope (geology, weathering, steepening, loss of vegetation) and what sets it off (intense or long
rain, snowmelt, earthquakes, erosion at the toe, excavation or loading, rapid drawdown). Made on 25 Dec 2026.

## Water and climate

### F09 · From rain to failure
The chain: rain infiltrates → pore pressure rises (or suction is lost) → effective stress falls → shear strength
falls → factor of safety drops below 1.

### F10 · Rainfall intensity–duration threshold
Log–log plot of mean intensity against duration with the line I = α·D^(−β). Caine (1980): I = 14.82·D^(−0.39), I in
mm/h and D in hours, from 73 events worldwide, for shallow landslides and debris flows and for rain lasting 10 minutes
to 10 days. Below the line slides are unlikely; above it they are possible, not certain (many false alarms). Thresholds
do not transfer between regions, and the line cannot see how wet the ground was before the rain. Caine's line is the
classic, not the current lower limit: the 2008 update (2,626 rainfall events) drew the global line 6 to 9 times lower,
so say so wherever his line is shown (Caine 1980, Geografiska Annaler A 62, 23–27; Guzzetti et al. 2007, 2008; Brunetti
et al. 2010; Vennari et al. 2014; Bogaard & Greco 2018; Guzzetti et al. 2020; USGS: verified 25 Dec 2026). Dots on such
a chart are invented: say "illustrative, not data" on the figure and in the caption. Made on 25 Dec 2026.

### F17 · Climate change and slopes
Warmer air holds more water, so rain comes in heavier bursts → more shallow slides and debris flows. Thawing
permafrost and retreating glaciers → rock-slope failures in high mountains. Long dry spells, then heavy rain →
cracks and fast infiltration. Not the same everywhere: it depends on the region and the type of landslide, and some
deep-seated slides may slow down where the climate turns drier (about 7 % more water vapour per °C of warming, IPCC
AR6 WGI 2021; IPCC SROCC; USGS; Gariano & Guzzetti 2016; Coe 2012: verified 23 Dec 2026). How much a glacier
"supports" a rock wall is debated, so say only that the walls lose strength and stability. Made on 23 Dec 2026.

### F22 · Drainage as a stabiliser
The same slope with a high and a lowered water table. Lower pore pressure → higher effective stress → more strength →
higher factor of safety. Kinds of drain: surface ditches, trench drains, sub-horizontal drains, wells.

### F24 · Suction in unsaturated slopes
Above the water table the pore water is in tension and pulls the grains together (extra strength). Rain fills the
pores, the suction goes, and the strength drops without any rise of the water table. Extended Mohr–Coulomb
(Fredlund et al. 1978): τ = c′ + (σ − u_a)·tan φ′ + (u_a − u_w)·tan φ_b. Check before use. Made on 25 Dec 2026.

## Stability analysis and design

### F11 · Limit equilibrium vs strength reduction
Limit equilibrium: a slip surface is assumed, the mass is cut into slices, FS = resisting / driving, and the search
keeps the lowest. Strength reduction with finite elements: c′ and tan φ′ are divided by a factor until the model
fails; that factor is FS and the failure surface appears by itself. No program names. Made on 25 Dec 2026.

### F12 · Peak and residual strength
Shear stress against displacement for a stiff clay: a peak, a drop, then the residual value after large movement,
when the particles have lined up along the slip surface. A first-time slide and a reactivated one sit at different
points of the curve (Skempton 1964: check before naming). No numbers. Made on 25 Dec 2026.

### F15 · Early-warning loop
Monitor → transmit → compare with thresholds → warn → respond → review the thresholds. The four elements of a
people-centred system (risk knowledge, monitoring and warning, communication, response capability): check the
wording against the UN source before use. Made on 25 Dec 2026.

### F21 · Slope stabilisation toolbox
Four families: change the geometry (unload the head, add a berm at the toe), drain, support (walls, piles, anchors,
nails), protect the surface (vegetation, erosion control). One small sketch each. Made on 20 Dec 2026.

### F23 · The observational method
Design for the most probable conditions, decide in advance what to measure and what to do if a limit is passed,
monitor during construction, act on the readings (Peck 1969, ninth Rankine Lecture, Géotechnique 19(2), 171–187: his
eight ingredients, the limits of the method and the word "trigger level" verified 22 Dec 2026). Starting from the most
probable conditions is Peck's version; later guidance usually starts from a more cautious estimate, so say "in Peck's
version". Made on 22 Dec 2026.

## Soil–structure

### F19 · The Winkler spring model
A footing on a bed of independent springs: p = k_s·w, with k_s in kN/m³. The springs do not talk to each other, so
the ground beside the footing does not move: the model's known weakness (Winkler 1867; a shear layer between
the springs, Pasternak 1954: verified 20 Dec 2026). Made on 20 Dec 2026.

### F20 · Size effect in plate load tests
k_s is not a soil constant: a wider loaded area stresses the ground deeper and settles more under the same pressure.
Terzaghi (1955): clay k_s = k_1·(B_1 / B); sand k_s = k_1·((B + B_1) / (2B))², with B_1 the plate width, usually
0.3 m (verified 18 Dec 2026). A short worked example is welcome, computed in the code and checked by hand. Made on 25 Dec 2026.

## More topics (added on 25 Dec 2026, when everything up to 3 Feb 2027 was made in one go)

### F29 · Stepped seasonal movement
Rain or wet seasons as bars, the displacement of a slow slide as a staircase above them: it runs in the wet months and
rests in the dry ones. A step that keeps going after the wet season is the warning. Schematic, no numbers. Made on 25 Dec 2026.

### F30 · Rain and pore pressure at depth
One storm, three depths: near the surface the pressure answers fast and sharply, deeper it answers later, lower and
for longer. Why a slope can fail after the rain has stopped. Schematic. Made on 25 Dec 2026.

### F31 · Trigger levels
A movement record with an attention, an alarm and an evacuation level: what each level means, who acts, and why the
levels are set on velocity and agreed before anything moves. Generic names, no numbers. Made on 25 Dec 2026.

### F32 · How rocks travel down a slope
Free fall on very steep faces, bouncing on steep ones, rolling and sliding on gentler ones (Ritchie 1963: check the angles). Made on 25 Dec 2026.

### F33 · Anatomy of a debris flow
Source, channel, fan; and in the surge itself the boulder front, the liquid body, the watery tail and the levees left behind. Made on 25 Dec 2026.

### F34 · Is this landslide active?
States of activity: active, suspended, reactivated, inactive (dormant, abandoned, stabilised, relict), on one time line
(WP/WLI 1993; Cruden & Varnes 1996: check the wording). Made on 25 Dec 2026.

### F35 · Which way does a landslide grow?
Distribution of activity: advancing, retrogressive, widening, enlarging, confined, diminishing (same sources as F34). Made on 25 Dec 2026.

### F36 · Surface vectors show the shape below
Rotational: down at the head, up at the toe. Translational: parallel to the slope everywhere. The direction of the
movement of surface points hints at the shape of the slip surface. Made on 25 Dec 2026.

### F37 · The infinite slope
Dry sand: F = tan φ′ / tan β. Water flowing parallel to the surface, at the surface: F = (γ′/γsat)·tan φ′ / tan β, about half.
Compute one example in the code. Made on 25 Dec 2026.

### F38 · Forces on one slice
Weight, normal force, pore pressure, mobilised shear, forces from the neighbours. More unknowns than equations, so
every method of slices makes an assumption about the forces between the slices. Made on 25 Dec 2026.

### F39 · Perched water
Rain stops on a thin layer that drains badly: a second, hidden water table high in the slope, far above the main one. Made on 25 Dec 2026.

### F40 · Water under pressure at the toe
A sand layer under clay, fed from uphill: at the toe the water wants to stand above the ground. It lifts the clay and takes its strength. Made on 25 Dec 2026.

### F41 · Rapid drawdown
A reservoir goes down faster than the water inside the slope: the support of the lake is gone, the pore pressure is still there. Made on 25 Dec 2026.

### F42 · Tension cracks
What a crack at the crest does: a shorter slip surface, water that pushes sideways with ½·γw·z², and a way in for rain. And what it tells: the slope has already moved. Made on 25 Dec 2026.

### F43 · What roots can do
Roots tie the top layer to the layer below and trees dry the soil; the slip surface of a deep slide passes under them. Root strength is lowest about 2 to 12 years after cutting (Sidle & Terry 1992: verified 25 Dec 2026). Made on 25 Dec 2026.

### F44 · A slope in an earthquake
The ground pushes the slope sideways with k·W; each time the push passes the resistance, the mass slides a little
(Newmark 1965). Acceleration, velocity and displacement one under the other, computed for an illustrative signal. Made on 25 Dec 2026.

### F45 · One factor or several?
Global factor of safety against partial factors: loads raised, strengths lowered, then checked against each other
(Eurocode 7: check the values shown). Made on 25 Dec 2026.

### F46 · Same factor of safety, different risk
Two slopes with the same mean factor of safety and a different scatter: the chance of falling below 1 is not the same. Computed with a normal distribution. Made on 25 Dec 2026.

### F47 · What presses under a footing
Contact pressure under a flexible and a rigid footing, on clay and on sand: four small sketches.

### F48 · The pressure bulb
Vertical stress under a strip and a square footing from the theory of elasticity (Boussinesq), computed in the code: how deep 10 % reaches.

### F49 · Three ways the ground can fail under a footing
General shear, local shear and punching, each with its load–settlement curve (Vesić). Made on 25 Dec 2026.

### F50 · A pile pushed sideways
The soil as springs along the pile that give way when pushed too far (p–y curves): deflection and bending moment with depth. (Hetényi 1946: verified 25 Dec 2026.) Made on 25 Dec 2026.

### F51 · Piles that hold a slope
A row of piles through the slip surface: the moving soil pushes, the stable ground holds, the soil arches between the piles.

### F52 · When a landslide blocks a river
Slide, lake, overtopping, breach, flood: five steps in one picture. Life times only if checked. Made on 25 Dec 2026.

### F53 · The zero reading
Movement is measured against the first survey: what happened before it is invisible. Start before the works start. Made on 25 Dec 2026.

### F54 · Smoothing noisy readings
A moving average over a short and a long window: the long one is calm but late. Computed on an illustrative record. Made on 25 Dec 2026.

## Made on 26 Dec 2026 (F55 to F137, 4 Feb to 3 May 2027)

All of these are made and scheduled; they stand here so that no topic is drawn twice.

### F55 · Total or effective?
Made on 26 Dec 2026.

### F56 · What a borehole can miss
Made on 26 Dec 2026.

### F57 · The plasticity chart
Made on 26 Dec 2026.

### F58 · How the ground moves behind a pit
Made on 26 Dec 2026.

### F59 · Aquifers in one section
Made on 26 Dec 2026.

### F60 · Reading a grading curve
Made on 26 Dec 2026.

### F61 · Choosing a foundation
Made on 26 Dec 2026.

### F62 · Four ways to drain a slope
Made on 26 Dec 2026.

### F63 · From the ground to the lab
Made on 26 Dec 2026.

### F64 · Settlement in three parts
Made on 26 Dec 2026.

### F65 · Types of retaining wall
Made on 26 Dec 2026.

### F66 · The compaction curve
Made on 26 Dec 2026.

### F67 · How stiff at which strain?
Made on 26 Dec 2026.

### F68 · Waves of an earthquake
Made on 26 Dec 2026.

### F69 · The cone of depression
Made on 26 Dec 2026.

### F70 · Four ways rock slopes fail
Made on 26 Dec 2026.

### F71 · The consolidation curve
Made on 26 Dec 2026.

### F72 · Pile types
Made on 26 Dec 2026.

### F73 · Permeability, from gravel to clay
Made on 26 Dec 2026.

### F74 · Hazard, exposure, risk
Made on 26 Dec 2026.

### F75 · How a pile passes its load on
Made on 26 Dec 2026.

### F76 · Improving the ground
Made on 26 Dec 2026.

### F77 · Three walls, three pressures
Made on 26 Dec 2026.

### F78 · What a flow net shows
Made on 26 Dec 2026.

### F79 · Reading a CPT
Made on 26 Dec 2026.

### F80 · Six ways a levee fails
Made on 26 Dec 2026.

### F81 · Rock mass: from intact to broken
Made on 26 Dec 2026.

### F82 · How a pit can fail
Made on 26 Dec 2026.

### F83 · A filter between two soils
Made on 26 Dec 2026.

### F84 · The phase diagram of soil
Made on 26 Dec 2026.

### F85 · Tunnel and support: one curve each
Made on 26 Dec 2026.

### F86 · Site investigation step by step
Made on 26 Dec 2026.

### F87 · Three triaxial tests
Made on 26 Dec 2026.

### F88 · What scour takes away
Made on 26 Dec 2026.

### F89 · Dam types
Made on 26 Dec 2026.

### F90 · Extensometers
Made on 26 Dec 2026.

### F91 · Pressure against movement
Made on 26 Dec 2026.

### F92 · The neutral plane
Made on 26 Dec 2026.

### F93 · Choosing a tunnel machine
Made on 26 Dec 2026.

### F94 · Three things frost needs
Made on 26 Dec 2026.

### F95 · How strong is it? Six strengths
Made on 26 Dec 2026.

### F96 · What geosynthetics do
Made on 26 Dec 2026.

### F97 · Same rock, same slope, two directions
Made on 26 Dec 2026.

### F98 · False alarm, missed alarm
Made on 26 Dec 2026.

### F99 · One load, many depths
Made on 26 Dec 2026.

### F100 · Ground shaking on three sites
Made on 26 Dec 2026.

### F101 · Four ways to inject grout
Made on 26 Dec 2026.

### F102 · The e-log p curve
Made on 26 Dec 2026.

### F103 · Mesh and boundaries
Made on 26 Dec 2026.

### F104 · Sampling often enough
Made on 26 Dec 2026.

### F105 · Where the water table really is
Made on 26 Dec 2026.

### F106 · The critical state
Made on 26 Dec 2026.

### F107 · Swelling potential
Made on 26 Dec 2026.

### F108 · Rough or smooth joint
Made on 26 Dec 2026.

### F109 · One value from ten tests
Made on 26 Dec 2026.

### F110 · Building with neighbours
Made on 26 Dec 2026.

### F111 · Drained or undrained?
Made on 26 Dec 2026.

### F112 · Temperature in the readings
Made on 26 Dec 2026.

### F113 · Two LiDAR surveys, one landslide
Made on 26 Dec 2026.

### F114 · Back analysis
Made on 26 Dec 2026.

### F115 · Which parameter matters most?
Made on 26 Dec 2026.

### F116 · Vibrating wire
Made on 26 Dec 2026.

### F117 · Dewatering methods
Made on 26 Dec 2026.

### F118 · Angle of the failure plane
Made on 26 Dec 2026.

### F119 · Which model for which soil?
Made on 26 Dec 2026.

### F120 · Pile groups
Made on 26 Dec 2026.

### F121 · Reading a borehole log
Made on 26 Dec 2026.

### F122 · Three kinds of seepage control
Made on 26 Dec 2026.

### F123 · Where cracks tell the story
Made on 26 Dec 2026.

### F124 · Slope angle, height, soil
Made on 26 Dec 2026.

### F125 · SPT, CPT or both?
Made on 26 Dec 2026.

### F126 · Probability of failure
Made on 26 Dec 2026.

### F127 · Consolidation with drains
Made on 26 Dec 2026.

### F128 · Rock support menu
Made on 26 Dec 2026.

### F129 · How far from a slope?
Made on 26 Dec 2026.

### F130 · Water in four places
Made on 26 Dec 2026.

### F131 · Reading a settlement plate
Made on 26 Dec 2026.

### F132 · Soil names by grain size
Made on 26 Dec 2026.

### F133 · Loads on a buried pipe
Made on 26 Dec 2026.

### F134 · Base shear of a wall
Made on 26 Dec 2026.

### F135 · Stages of a trial pit
Made on 26 Dec 2026.

### F136 · The life of an excavation
Made on 26 Dec 2026.

### F137 · How deep are they?
Made on 26 Dec 2026.

## When the pool runs low

When fewer than 5 topics are left, add 8 new ones in the same form (next free numbers, never a repeat), in the same
commit as the day's figure. Stay inside these themes: landslide behaviour and forecasting, displacement and pore
pressure monitoring, slope stability analysis, water and climate effects on slopes, soil–structure basics. Concepts
only.
