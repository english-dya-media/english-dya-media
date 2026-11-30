# Looks of this series' characters, made with chars.spec() (see babak/cast.py for examples). Keep a look fixed once
# a part with it is published.
from chars import spec

# ---- part 1: Khosrow as a young prince (long black curls, a short black beard, a small gold crown with a blue jewel, a crimson brocade
# robe with gold, a royal blue cloak; as king later the same with a taller crown), his father King Hormoz (grey-streaked beard, a tall
# crown with red jewels, a dark crimson robe, a dark green cloak), his grandfather Anushirvan in the dream (long white beard, the tallest
# crown, a white robe with gold, a gold cloak: a figure of light), Shapur the painter (a cheerful young man with a light beard, a teal cap,
# an ochre tunic under a cream painter's apron spotted with paint), a farmer (grey-brown beard, a straw-coloured cap, a brown tunic), and
# Farhad on Mount Bisotun in the hook (very tall and broad, wild hair: seen only as a dark shape against the moonlit rock until part 6)
KHOSROW = spec(kind="man", skin="light", hair="long_curly", hair_col="#120c09", beard="short", beard_col="#120c09", head="crown", crown_h=0.9,
               jewel="#b8121c", jewel2="#1c4aa8", garment="robe", col="#a01c2a", col2="#6a0e18", pattern="brocade", cloak="#1e2e6a",
               cloak2="#141e48", cloak_hi="#c9a24a", belt=None, sash="#c9a24a", cuff="#f0d48a", trim="#f0d48a", iris="#2a1a10", build=1.05)
HORMOZ = spec(kind="man", skin="light", hair="long_curly", hair_col="#5a524a", beard="full", beard_col="#6a625a", head="crown", crown_h=1.4,
              jewel="#b8121c", jewel2="#b8121c", garment="robe", col="#6a1420", col2="#440a14", pattern="brocade", cloak="#1e4a32",
              cloak2="#12301e", cloak_hi="#c9a24a", belt=None, sash="#c9a24a", cuff="#f0d48a", trim="#f0d48a", iris="#3a2a1a", build=1.1, grey=0.1)
ANUSHIRVAN = spec(kind="old", skin="old", hair="long_curly", hair_col="#e8e2d8", beard="white", head="crown", crown_h=1.7, jewel="#1c4aa8",
                  jewel2="#2a8a5a", garment="robe", col="#f4f0e6", col2="#d4ccbc", pattern="brocade", cloak="#e0c070", cloak2="#a8882e",
                  cloak_hi="#fff0b8", belt=None, sash="#e0c070", cuff="#f6e2a0", trim="#f6e2a0", iris="#3a2a1a", build=1.04)
SHAPUR = spec(kind="man", skin="olive", hair="short", hair_col="#1a120c", beard="light", beard_col="#1a120c", head="cap", head_col="#1e7a6a",
              garment="tunic", col="#c88a3a", col2="#9a6424", pattern="plain", apron="#efe4cc", apron_strap="#8a6a42", belt="#5a3a1e",
              buckle=False, cuff="#e8d4a8", trim="#1e7a6a", trousers="#5a4a3a", boots="#4a3020", iris="#2a170c", build=0.95)
FARMER = spec(kind="man", skin="tan", hair="short", hair_col="#4a3a2a", beard="full", beard_col="#6a5e50", head="cap", head_col="#c8b07a",
              garment="tunic", col="#7a5a3a", col2="#5a4028", pattern="plain", belt="#a08a5a", buckle=False, cuff="#a88a62", trim="#a88a62",
              trousers="#5a4a38", boots="#3a2818", iris="#2a170c", build=1.0, grey=0.1)
FARHAD_DARK = spec(kind="man", skin="tan", hair="long_curly", hair_col="#0c0a0e", beard="full", beard_col="#0c0a0e", head="none", garment="tunic",
                   col="#2a2a34", col2="#1a1a22", pattern="plain", belt="#14141a", buckle=False, cuff="#2a2a34", trim="#2a2a34",
                   trousers="#1e1e26", boots="#121218", iris="#1a1010", build=1.3, bs=1.1)
COURTIER = spec(kind="man", skin="tan", hair="short", hair_col="#140e0a", beard="full", beard_col="#140e0a", head="turban", head_col="#f0e8d8",
                garment="robe", col="#2a5a6a", col2="#1a3e4a", pattern="plain", belt=None, sash="#c9a24a", cuff="#e0d0a8", trim="#e0d0a8",
                iris="#2a170c")
GUARD = spec(kind="man", skin="olive", hair="short", hair_col="#120c08", beard="short", beard_col="#120c08", head="helmet",
             helm=("#5a3c14", "#a8782a", "#ecc66a"), plume="#a01c2a", garment="tunic", col="#6a1a22", col2="#4a0e16", pattern="scales",
             scale_col="#c8a050", belt="#3a2414", buckle=True, cuff="#c9a24a", trim="#c9a24a", trousers="#3a2e24", boots="#3a2414", iris="#2a170c")
KHOSROW_NIGHT = dict(KHOSROW, head="none", cloak=None)          # Khosrow at night, without his crown and cloak (asleep; in the dream)
SHIRIN_VISION = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#f0e8d8", scarf_edge="#e8c060", diadem=True,
                     garment="dress", col="#f0e8d8", col2="#d8ccb4", pattern="plain", hs=0.95, bs=0.95, belt=None, cuff="#e8c060", trim="#e8c060",
                     iris="#2a1a10")                                   # the veiled figure of light in the dream (Shirin is first seen in part 2)
