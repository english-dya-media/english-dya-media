# Backlog of Shorts

Made so far: see `episodes.json`. **Shorts 1 to 138 are made** (10 to 49 on 25 Dec 2026, 50 to 138 on 26 Dec 2026, scheduled up to 3 May 2027), so the next run first adds new rows from 139 on. Take the first number that is not there, and never repeat a topic of the table, of the list "Made on 26 Dec 2026" below, or of the 3D clips.
3D cut-away lessons (26 Dec 2026 to 3 Feb 2027, forty of them, `studio/site3d/cutaways.json`) already explain, without worked examples in the video, the ideas of rows 12 (piping under a dam, sand boils behind a levee), 21 (dewatering, sinking cities), 22 and 23 (piles), 24 (retaining wall and water), 25 (cutting the toe), 26 (drains and preloading), 28 (steady or speeding up; not the inverse-velocity plot itself), 29 (swelling clay) and 30 (leaning tower).
Each row gives the hook, the idea, an example to **recompute in code** and a picture to build it around. The figures
in the examples were worked by hand on 17 Dec 2026; `node episode.js info` must reproduce them before use.

| # | topic | hook | idea and worked example | picture |
|---|---|---|---|---|
| 10 | Active and passive pressure | Why is soil easier to hold back than to push into? | Rankine: Ka = tan²(45° − φ′/2), Kp = tan²(45° + φ′/2). φ′ = 30° → 1/3 and 3, nine times apart. 4 m wall, γ = 18, dry, c′ = 0: Pa = ½KaγH² = 48 kN/m, Pp = 432 kN/m. | A wall moving away from the soil (small wedge) and into it (large wedge), the two pressure triangles. |
| 11 | Darcy's law | How fast does water move through soil? | v = k·i. With i = 0.5: sand, k = 1e-4 m/s → 4.3 m/day; clay, k = 1e-9 m/s → 16 mm/year. That gap is why clay drains so slowly (Short 02). | A permeameter with coloured water threads racing through sand and crawling through clay. |
| 12 | Quick condition | Can flowing water make sand float? | Upward seepage lowers effective stress: σ′ = z(γ′ − i·γw). It reaches zero at ic = γ′/γw; with γsat = 20 kN/m³, ic = 1.04. | A tank with rising flow, a weight that sinks when i reaches ic; the base of an excavation heaving. |
| 13 | Flow nets | How much water leaks under a sheet pile? | q = k·H·Nf/Nd per metre. k = 1e-5 m/s, H = 6 m, Nf = 4, Nd = 12 → 2e-5 m³/s = 1.73 m³/day per metre. | Flow lines and equipotentials drawn one by one under a sheet pile. |
| 14 | Capillarity and suction | Why does a sandcastle stand when dry sand will not? | Menisci between grains pull them together: suction adds effective stress. Capillary rise hc = 4T/(γw·d), T = 0.073 N/m: pore 0.1 mm → 0.3 m; 0.001 mm → 30 m. Too much water and the menisci vanish. | Grain view with water bridges; a sandcastle drying out and flooding. |
| 15 | Compaction | Why do we add water before compacting soil? | Water lets grains slide into a denser packing up to the optimum water content; beyond it, water takes the space. ρd = ρ/(1 + w): 2.05 Mg/m³ at w = 12 % → 1.83 Mg/m³. | A roller, the Proctor curve growing to its peak, the zero-air-voids line. |
| 16 | Atterberg limits | When does clay stop being a solid? | Shrinkage, plastic and liquid limits mark the change of state with water content. PI = LL − PL: 55 − 25 = 30, a high-plasticity clay. | A water-content slider with a sample crumbling, moulding and flowing. |
| 17 | Mohr's circle | How does soil decide when to fail? | The circle through σ′3 and σ′1 grows until it touches τf = c′ + σ′·tan φ′. σ′3 = 100 kPa, φ′ = 30°, c′ = 0 → failure at σ′1 = σ′3·tan²(45° + φ′/2) = 300 kPa. | A triaxial sample being squeezed next to its growing circle and the failure line. |
| 18 | Drained and undrained | Why can clay fail right after construction, or years later? | Fast loading: water cannot drain, strength is the undrained strength. Slow: pore pressures settle and c′, φ′ govern. An embankment is least safe at the end of construction; a cutting is least safe in the long term. | Two timelines of FoS, one for a fill and one for a cut, with the pore-pressure bar of Short 02. |
| 19 | Overconsolidation | Why does some clay barely settle under a new building? | Clay remembers its largest past stress σ′p. Below it, it recompresses stiffly (Cr); above it, it follows the virgin line (Cc). H = 4 m, e0 = 0.9, σ′ 100 → 200 kPa: normally consolidated (Cc = 0.30) → 190 mm; overconsolidated (Cr = 0.05) → 32 mm. | The e–log σ′ curve with its kink, two buildings settling by different amounts. |
| 20 | Stress below a footing | How deep does a building's weight reach? | 2:1 method: Δσ = Q/((B + z)(L + z)). 2 m × 2 m footing with 400 kN (100 kPa): 2 m down → 25 kPa; 4 m down → 11 kPa. That is why boreholes go to about twice the footing width. | The load spreading with depth, the pressure fading in colour. |
| 21 | Dewatering | Why can pumping groundwater crack the building next door? | Lowering the water table raises effective stress (Short 01 in reverse), and the ground compresses. Lowered 3 m, γ = 18, γsat = 20: Δσ′ below = (γw − (γsat − γ))·3 = 23 kPa. | Wells drawing the water table down under a neighbour, the stress bar shifting from blue to orange. |
| 22 | Pile capacity | How does a pile carry load? | Shaft friction plus end bearing. 0.5 m diameter, 15 m long, fs = 50 kPa, qb = 3000 kPa → shaft 1178 kN + base 589 kN = 1767 kN. | A pile with arrows along the shaft and under the toe filling two bars. |
| 23 | Negative skin friction | How can soil pull a pile down? | Soil that settles around a pile drags it down instead of holding it up; the neutral plane is where the direction flips. | Fill placed on soft clay beside a pile, the friction arrows flipping above the neutral plane. |
| 24 | Retaining wall checks | Three ways a retaining wall can fail | Sliding, overturning and bearing failure, each with its factor of safety. Reuse the 4 m wall of #10 (Pa = 48 kN/m) with a gravity wall and compute the three. | One wall failing in three different ways, three gauges. |
| 25 | Cutting the toe | Why does digging at the foot of a slope start a landslide? | The toe is the part that resists. FoS = resisting ÷ driving moment about the circle centre: removing toe weight lowers the resisting moment. Use simple illustrative moments and say they are illustrative. | An excavator at the toe, the slip circle, the resisting arrow shrinking. |
| 26 | Drains and preloading | How do you make clay settle in months, not years? | Follow-up of Short 02: vertical drains shorten the drainage path sideways, and a temporary surcharge gets the settlement over before building. Keep to the square law of 02 and say "roughly"; radial theory is beyond a Short. | Drains installed, the pressure colour of Short 02 fading towards each drain, a surcharge removed. |
| 27 | Piezometer | How do we measure water pressure inside the ground? | A standpipe: water rises to the pressure head, u = γw·hw; 4.2 m above the tip → 41 kPa. Sealed sensors do the same faster in clay. | A standpipe filling to its level beside a sealed tip with a diaphragm. |
| 28 | Inverse velocity | Can we predict the day a slope will fail? | As failure approaches, movement accelerates. Plot 1 ÷ velocity against time: the trend heads for zero, and where it lands is the forecast (Fukuzono's method). Use illustrative readings and say so. | Displacement speeding up; the inverse-velocity points falling on a line that hits the axis. |
| 29 | Swelling clay | Why do some houses crack every dry season? | Some clays swell when wet and shrink when dry, lifting and dropping light structures. Depth of seasonal moisture change matters; deeper footings sit below it. | A house on clay through wet and dry seasons, the active zone breathing. |
| 30 | Leaning towers | Why does a tower lean? | Uneven soft ground settles unevenly: differential settlement tilts the structure, and the tilt adds load on the low side. | A tower on a clay layer of varying thickness, tilting as Short 02's consolidation runs at two speeds. |
| 31 | How small is clay | How small is a grain of clay? | Sand 0.063–2 mm, silt 0.002–0.063 mm, clay below 0.002 mm (ISO 14688). × 10,000: a clay grain of 0.002 mm becomes a 2 cm coin, a 2 mm sand grain becomes 20 m. Surface per kilogram grows with 1/d. | Grains blown up step by step until the clay grain is a coin and the sand grain a house. |
| 32 | Void ratio | This jar is full of sand. Is there still room for water? | 1 litre jar, 380 ml of water fits in: n = 0.38, e = 0.38/0.62 = 0.61; dry 0.62 × 2.65 = 1.64 kg, full of water 2.02 kg (23 % more). | A jar of grains, water rising in the gaps, the grains packing when shaken. |
| 33 | Middle third | Why must the load stay in the middle third? | B = 3 m, V = 300 kN/m. e = 0 → 100 kPa; 0.3 → 160/40; 0.5 = B/6 → 200/0; 0.8 → 2·300/(3·0.7) = 286 kPa over 2.1 m. | A footing with a load that slides sideways and the pressure block under it changing shape. |
| 34 | At-rest pressure | Why must a basement wall be stronger than a garden wall? | φ′ = 30°: Ka = 1/3, K0 = 1 − sin φ′ = 0.5 (Jaky). H = 3 m, γ = 18: 27.0 and 40.5 kN/m, a factor of 1.5. | Two walls side by side: one leans out, one is propped by floors. |
| 35 | Shear box | How do you measure the strength of sand? | Normal stress 50/100/150 kPa → shear strength 35/70/105 kPa → tan φ′ = 0.70, φ′ = 35°. | A split box, the push growing, three points falling on a line. |
| 36 | Vertical cut | How deep can you cut clay, straight down, with no support? | cu = 25 kPa, γ = 18: 4cu/γ = 5.6 m; with a tension crack 2.67cu/γ = 3.7 m. Safety message: never enter an unsupported cut. | A cut getting deeper, a crack opening at the top, the block sliding. |
| 37 | Empty pool | Why can an empty pool pop out of the ground? | Pool 8 × 4 × 1.5 m, concrete 0.2 m thick, 24 kN/m³: 356 kN (36 t); water inside 48 t; base 8.4 × 4.4 = 36.96 m². Water 1 m above the base lifts 37 t. | A pool in the ground, the water table rising, the pool coming up. |
| 38 | Hazen's rule | Can one sieve test tell you how fast water runs through sand? | k [cm/s] ≈ D10² [mm²] for clean, loose, uniform sand (Hazen, 1892). D10 = 0.2 mm → 0.04 cm/s = 4e-4 m/s ≈ 35 m/day at a gradient of 1; half the size → a quarter. | A stack of sieves, the grading curve, the finest 10 %. |
| 39 | Base heave | Why can the bottom of a pit come up? | F = Nc·cu/(γ·H), Nc = 5(1 + 0.2H/B) for a long pit (Skempton). B = 10 m, cu = 30, γ = 17: H = 4 → 2.4, 8 → 1.3, 11 → 0.98. | A pit getting deeper in soft clay, the clay moving round the wall. |
| 40 | Bottom burst | The pit is dry. Why does the bottom suddenly burst? | Clay γ = 19 over sand at 12 m with its water level 2 m down: u = 98.1 kPa. Dig 5/6/7 m → F = 1.36/1.16/0.97. | A clay lid getting thinner over sand under pressure. |
| 41 | Dilatancy | Why does wet sand turn dry around your foot? | Reynolds (1885): dense sand has to expand to shear. Loose φ′ ≈ 33°, dense peak above 40° (Bolton 1986: φcv + 0.8ψ). | A foot on wet sand, grains climbing over each other, water going down. |
| 42 | Load beside a wall | Can a parked truck push a wall over? | Wall of 10: 48 kN/m at H/3 → 64 kNm/m. 20 kPa on the ground: Ka·q·H = 26.7 kN/m at H/2 → 53.3. Together 117 kNm/m. | The triangle of the soil and the rectangle of the load pushing on one wall. |
| 43 | Creep settlement | Why can a building on soft clay keep settling for a hundred years? | Secondary compression s = Cα·H·log10(t2/t1): 0.01 × 5 m × 1 = 50 mm for years 1–10, and 50 mm more for years 10–100. | Settlement against time, first on a normal axis, then on a logarithmic one. |
| 44 | Slope height | Can a slope be too high? | Dry sand: F = tan 34°/tan 27° = 1.32 at any height. Clay, undrained: F = cu/(0.181·γ·H) (Taylor), cu = 30, γ = 18: 5 m → 1.84, 10 m → 0.92. | A sand slope and a clay slope growing side by side. |
| 45 | Filter rule | How can gravel stop sand, but let water through? | Terzaghi: D15(filter) ≤ 4·d85(soil) and ≥ 4·d15(soil). Soil d15 = 0.1, d85 = 0.5 mm → 0.4 to 2 mm. | Grains caught at the filter while the water passes. |
| 46 | Pile group | One pile settles 5 mm. What do nine piles do? | At the same load per pile the group settles about n^0.5 times as much (Fleming et al.; exponent 0.4–0.6): 4 piles × 2, 9 piles × 3 → 15 mm. | Stress bulbs of single piles overlapping into one. |
| 47 | RQD | How good is this rock? | Pieces ≥ 10 cm: 38 + 25 + 22 + 15 = 100 cm of a 150 cm run → 67 %, fair (Deere: > 90 excellent, 75–90 good, 50–75 fair, 25–50 poor, < 25 very poor). | A core box and a ruler. |
| 48 | Vane test | How do you measure the strength of clay without digging it out? | cu = T/(3.665·D³) for H = 2D: D = 65 mm, T = 30 N·m → 29.8 kPa. Remoulded 10 kPa → sensitivity 3. | A four-bladed vane turning in clay, the torque curve. |
| 49 | Differential settlement | A house sinks 5 cm, and nothing cracks. How? | Angular distortion over 6 m: 20 mm = 1/300 (first cracks), 40 mm = 1/150 (frame damage), 12 mm = 1/500 (safe limit) (Skempton and MacDonald 1956; Bjerrum 1963). | A frame going down evenly, then one column more than the other. |

Topics left for later: arching in a silo, California bearing ratio, a rock block with water in the joint, a slope in an earthquake.

## Made on 26 Dec 2026 (Shorts 50 to 138, 4 Feb to 3 May 2027)

- 50 Relative density
- 51 Artesian water
- 52 Set per blow
- 53 Angle of repose
- 54 Water under a footing
- 55 CBR
- 56 Water content
- 57 Sliding on a plane
- 58 Shear wave velocity
- 59 Compression index
- 60 The silo effect
- 61 Pile set-up
- 62 Water lifts a dam
- 63 Thin layers
- 64 The rhythm of the ground
- 65 One truck, how many cars?
- 66 Too small to sieve
- 67 Slide or topple?
- 68 The worst wedge
- 69 Clay with a temper
- 70 One burst pipe
- 71 A hammer for rock
- 72 A house near the edge
- 73 The push of water
- 74 The ground a tunnel steals
- 75 How deep does frost go?
- 76 Same ground, two numbers
- 77 Read the torque
- 78 Sand settles at once
- 79 Fresh water under an island
- 80 Three times the stress
- 81 The key under a wall
- 82 Strength in five minutes
- 83 Why lime dries wet clay
- 84 A slope in an earthquake
- 85 Liquid holds the trench
- 86 The new neighbor
- 87 Who carries the tower?
- 88 Strength in your hand
- 89 Will this sand liquefy?
- 90 Why does an hourglass run evenly?
- 91 Can this pile carry it?
- 92 A sheet under the road
- 93 How far can a landslide run?
- 94 One meter of clay
- 95 How many bolts hold this roof?
- 96 What does 100 kPa feel like?
- 97 Timing water through clay
- 98 Clay that turns to milk
- 99 A jar of sand
- 100 One thousand meters down
- 101 The bucket that lies
- 102 Turn or bend?
- 103 Water prefers sideways
- 104 Soil in an earthquake
- 105 Stiff when it barely moves
- 106 How far does a pump reach?
- 107 Why engineers like mixed sizes
- 108 The echo of a pile
- 109 When is soil full?
- 110 Why struts carry extra
- 111 Why longer strips hold
- 112 One step, 32 times
- 113 Does an open pile fill up?
- 114 Why a big rock is weaker
- 115 How much water in the pit?
- 116 Weight at the foot
- 117 Same load, different pressure
- 118 Why build a hill in steps?
- 119 How good is this rock?
- 120 Sand that carries itself
- 121 One value from ten tests
- 122 Holding a building down
- 123 How deep must the wall go?
- 124 When the floor starts to dance
- 125 Sand or clay? The cone knows
- 126 Ask the whole field
- 127 How deep should you drill?
- 128 Rough cracks hold
- 129 Where a dam may leak
- 130 How long does a tunnel wait?
- 131 One number for the water
- 132 Keep the big roller away
- 133 The hard crust
- 134 When will it stop?
- 135 Never quite the same
- 136 How far does a hammer reach?
- 137 How heavy is a cage of stones?
- 138 A building that weighs nothing
