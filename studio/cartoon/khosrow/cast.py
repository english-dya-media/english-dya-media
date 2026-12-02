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

# ---- part 2: Shirin (light skin, long black braids falling from under a sky-blue scarf with a white edge, a crown of small gold leaves, a white
# riding dress with sky-blue and gold, lashes), the same with a dark blue travelling cloak for her ride before dawn, and three of her ladies
# (rose, green, saffron scarves)
SHIRIN = spec(kind="woman", skin="light", hair="none", hair_col="#0e0908", beard=None, head="scarf", scarf_col="#6ea8de", scarf_edge="#f4f6fa",
              leaf_crown=True, braids=True, braid_tie="#e0b040", garment="dress", col="#f4f1ea", col2="#cfc6b4", pattern="plain", hs=0.95, bs=0.95,
              belt=None, sash="#6ea8de", cuff="#e0b040", trim="#6ea8de", boots="#4a3a5a", iris="#1a0e08")
SHIRIN_CLOAK = dict(SHIRIN, cloak="#1e2a50", cloak2="#141c38", cloak_hi="#6ea8de")
LADY_A = spec(kind="woman", skin="tan", hair="none", hair_col="#1a100a", beard=None, head="scarf", scarf_col="#d86a8a", scarf_edge="#f6e0e6",
              braids=True, braid_tie="#f6e0e6", garment="dress", col="#f0c8d2", col2="#c898a8", pattern="plain", hs=0.95, bs=0.92, belt=None,
              cuff="#d86a8a", trim="#d86a8a", iris="#2a170c")
LADY_B = spec(kind="woman", skin="olive", hair="none", beard=None, head="scarf", scarf_col="#3a8a6a", scarf_edge="#e0f0e4", garment="dress",
              col="#cfe6d2", col2="#9ac0a2", pattern="plain", hs=0.95, bs=0.93, belt=None, cuff="#3a8a6a", trim="#3a8a6a", iris="#2a170c")
LADY_C = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#e0a030", scarf_edge="#fff0c8", garment="dress",
              col="#f6e6c0", col2="#d8c08a", pattern="plain", hs=0.95, bs=0.93, belt=None, cuff="#e0a030", trim="#e0a030", iris="#2a170c")

# ---- part 3: Mahin Banu, queen of Armenia, Shirin's aunt (older and kind: a plum scarf with a silver edge, a crown of silver leaves, a plum
# brocade dress), the old counsellor Bozorg-Omid (white beard, a white turban, a dark blue robe with a gold sash), a maid of Khosrow's palace
# in Mada'in (a plum scarf, a rust-coloured dress) and the king's messenger (a crimson cap and tunic, a riding belt)
MAHIN_BANU = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#5a2a5a", scarf_edge="#d8dce4", leaf_crown=True,
                  crown_cols=("#5a5e68", "#c8ccd6", "#f4f6fa"), garment="dress", col="#7a3a6a", col2="#4a1a40", pattern="brocade", hs=0.95, bs=0.95,
                  belt=None, cuff="#d8dce4", trim="#d8dce4", iris="#3a2a1a")
COUNSELLOR = spec(kind="old", skin="old", hair="short", hair_col="#d8d2c8", beard="white", head="turban", head_col="#f0ece0", garment="robe",
                  col="#2e3a5e", col2="#1e2640", pattern="plain", belt=None, sash="#c9a24a", cuff="#c9a24a", trim="#c9a24a", iris="#3a2a1a", build=1.0)
MAID = spec(kind="woman", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#5a3a6a", scarf_edge="#e8d8c0", garment="dress",
            col="#c8743a", col2="#9a5428", pattern="plain", hs=0.95, bs=0.93, belt=None, cuff="#5a3a6a", trim="#e8d8c0", iris="#2a170c")
MESSENGER = spec(kind="man", skin="olive", hair="short", hair_col="#120c08", beard="short", beard_col="#120c08", head="cap", head_col="#8a1a22",
                 garment="tunic", col="#9a2a26", col2="#6a1a18", pattern="plain", belt="#3a2414", buckle=True, cuff="#c9a24a", trim="#c9a24a",
                 trousers="#4a3a2e", boots="#3a2414", iris="#2a170c")

# ---- part 4: Khosrow as king (the same look with a taller crown), the rebel general Bahram Chubin (tall and lean, a black beard, a dark
# steel helmet with a black plume, black lamellar armour, a black cloak lined with dark red), his soldiers in black, two young nobles who
# play polo on Khosrow's side (crimson and gold), and a musician at Mahin Banu's feast
KHOSROW_KING = dict(KHOSROW, crown_h=1.3)
BAHRAM = spec(kind="man", skin="tan", hair="short", hair_col="#0c0a0a", beard="full", beard_col="#0c0a0a", head="helmet",
              helm=("#1c1c24", "#44444e", "#9a9aa8"), plume="#0c0c10", helm_zig="#8a8a96", garment="tunic", col="#26262e", col2="#16161c",
              pattern="scales", scale_col="#5e5e6c", cloak="#18141a", cloak2="#0e0a0e", cloak_hi="#7a1a1e", belt="#3a1a14", buckle=True,
              cuff="#7a1a1e", trim="#7a1a1e", trousers="#1e1e24", boots="#141418", iris="#1a0e08", build=0.96, bs=1.05)
REBEL = dict(GUARD, helm=("#1c1c24", "#3e3e48", "#7a7a88"), plume="#0c0c10", helm_zig="#6a6a76", col="#26262e", col2="#16161c",
             scale_col="#4a4a58", cuff="#3e3e48", trim="#3e3e48", trousers="#1e1e24", boots="#141418")
NOBLE_A = spec(kind="man", skin="light", hair="short", hair_col="#1a120c", beard="short", beard_col="#1a120c", head="cap", head_col="#a01c2a",
               garment="tunic", col="#b0242e", col2="#7a141c", pattern="plain", belt="#c9a24a", buckle=True, cuff="#f0d48a", trim="#f0d48a",
               trousers="#3a2a24", boots="#3a2414", iris="#2a170c")
NOBLE_B = spec(kind="man", skin="olive", hair="short", hair_col="#120c08", beard="light", beard_col="#120c08", head="cap", head_col="#f0e8d8",
               garment="tunic", col="#a01c2a", col2="#6a0e18", pattern="plain", belt="#c9a24a", buckle=True, cuff="#f0d48a", trim="#f0d48a",
               trousers="#3a2a24", boots="#3a2414", iris="#2a170c")

# ---- part 5: the Roman emperor (Caesar: old, a white beard, a jewelled gold crown, an imperial purple robe with gold, a gold cloak), his
# daughter Maryam (golden braids under a white scarf with a gold edge and a gold diadem, a white and gold dress, grey-blue eyes; a small
# gold cross on a chain is drawn by the scenes: `pendant` in khosrow/p05_scenes.py) and Roman guards (bronze helmets with purple crests)
CAESAR = spec(kind="old", skin="light", hair="short", hair_col="#e8e2d8", beard="white", head="crown", crown_h=1.2, jewel="#1c4aa8", jewel2="#b8121c",
              garment="robe", col="#5a1e5e", col2="#3a0e3e", pattern="brocade", cloak="#d8a838", cloak2="#9a7424", cloak_hi="#fff0b0", belt=None,
              sash="#e0b040", cuff="#f6e2a0", trim="#f6e2a0", iris="#3a3a4a", build=1.06)
MARYAM = spec(kind="woman", skin="light", hair="none", hair_col="#c8922a", hair_hi="#f2cc6a", beard=None, head="scarf", scarf_col="#f6f2ea", scarf_edge="#e0b040",
              diadem=True, braids=True, braid_tie="#e0b040", garment="dress", col="#f6f2ea", col2="#d8ccb4", pattern="brocade", hs=0.95, bs=0.97,
              belt=None, sash="#e0b040", cuff="#e0b040", trim="#e0b040", boots="#8a6a3a", iris="#4a6a8a")
ROMAN = dict(GUARD, helm=("#7a5a2a", "#d8b45a", "#fff0b8"), plume="#6a2a7a", col="#6a2a6a", col2="#4a1a4a", scale_col="#d8b45a", cuff="#d8b45a",
             trim="#d8b45a", trousers="#3a2a2a")

# ---- part 6: Farhad seen for the first time (very tall and broad: bs 1.15, build 1.3; wild black curls and a full black beard, no hat; a
# plain slate-grey tunic dusty from the stone, a leather belt, brown trousers and boots: a craftsman's simple clothes), a young shepherd (a
# felt cap, a cream wool tunic), an older shepherd (the farmer's look of part 1), the palace maid of part 3 gossiping in the bazaar of
# Mada'in and a merchant there (a saffron turban, a green robe)
FARHAD = spec(kind="man", skin="tan", hair="long_curly", hair_col="#16100c", hair_hi="#3a2a20", beard="full", beard_col="#16100c", head="none",
              garment="tunic", col="#6a7480", col2="#4a525e", pattern="plain", belt="#5a3a1e", buckle=False, cuff="#8a929c", trim="#8a929c",
              trousers="#4a3a2e", boots="#3a2818", iris="#2a170c", build=1.3, bs=1.15)
SHEPHERD = spec(kind="man", skin="tan", hair="short", hair_col="#2a1a10", beard="light", beard_col="#2a1a10", head="cap", head_col="#8a6a42",
                garment="tunic", col="#e0d2b0", col2="#b8a682", pattern="plain", belt="#6a4a2a", buckle=False, cuff="#a08a62", trim="#a08a62",
                trousers="#6a5a44", boots="#4a3220", iris="#2a170c", build=0.95)
OLD_SHEPHERD = dict(FARMER)
MERCHANT = spec(kind="man", skin="olive", hair="short", hair_col="#140e0a", beard="full", beard_col="#140e0a", head="turban", head_col="#d8a840",
                garment="robe", col="#3a6a4a", col2="#244a32", pattern="plain", belt=None, sash="#c84a2a", cuff="#e0d0a8", trim="#e0d0a8",
                iris="#2a170c", build=1.05)

# ---- part 8: the old woman who carries Khosrow's lie to Bisotun (bent and thin, old skin, a dark brown scarf and dress, a walking stick)
OLD_WOMAN = spec(kind="woman", skin="old", hair="none", hair_col="#bdb6ad", beard=None, head="scarf", scarf_col="#3e3028", scarf_edge="#7a6a58",
                 wrinkles=True, garment="dress",
                 col="#4a3a32", col2="#2e241e", pattern="plain", hs=0.95, bs=0.86, belt=None, sash="#6a5040", cuff="#6a5a4a", trim="#7a6a58",
                 boots="#2a2018", iris="#3a2a1a", build=0.92)

# ---- part 9: the court musicians Barbad (Khosrow's: a full black beard, a wine-red cap, a teal-green brocade robe with a gold sash; he plays
# the lute) and Nakisa (younger, a short brown beard, a saffron turban, a violet robe; he plays the chang, an angular harp drawn by the
# scenes: `chang` in khosrow/p09_scenes.py), Shirin as a bride (a crimson scarf with a gold edge over her white dress, her leaf crown and
# braids), Khosrow years later (grey in his beard) and his son Shiruyeh (Maryam's son: a young man with cold grey eyes, a thin black
# beard, a prince's low crown with green stones, a near-black green brocade robe and a black cloak)
BARBAD = spec(kind="man", skin="olive", hair="short", hair_col="#1a120c", beard="full", beard_col="#1a120c", head="cap", head_col="#7a1a2a",
              garment="robe", col="#2a6a5a", col2="#1a4a3e", pattern="brocade", belt=None, sash="#c9a24a", cuff="#f0d48a", trim="#f0d48a",
              iris="#2a170c", build=1.02)
NAKISA = spec(kind="man", skin="light", hair="short", hair_col="#3a2414", beard="short", beard_col="#3a2414", head="turban", head_col="#e0a030",
              garment="robe", col="#5a3a7a", col2="#3a2452", pattern="plain", belt=None, sash="#e0b040", cuff="#e8d4a8", trim="#e0b040",
              iris="#2a170c", build=0.95)
SHIRIN_BRIDE = dict(SHIRIN, scarf_col="#b8202e", scarf_edge="#f0d48a", sash="#b8202e", trim="#b8202e")
KHOSROW_OLD = dict(KHOSROW_KING, grey=0.6)
SHIRUYEH = spec(kind="man", skin="light", hair="short", hair_col="#0c0a0a", beard="light", beard_col="#0c0a0a", head="crown", crown_h=0.7,
                jewel="#1e6a46", jewel2="#1e6a46", garment="robe", col="#1c2a22", col2="#101a14", pattern="brocade", cloak="#121014",
                cloak2="#08070a", cloak_hi="#4a4030", belt=None, sash="#5a4a2a", cuff="#8a7a4a", trim="#8a7a4a", iris="#9aaab4", build=0.95)

# ---- part 10: Shiruyeh as king (the tall crown of his father), his soldiers (dark armour with green plumes), the old king in prison
# (no crown, no cloak, grey in his beard), Shirin in mourning (a black scarf and a dark dress, no crown) and Shirin in her finest clothes
# for the tomb (a white scarf with a gold edge, a white and gold brocade dress, her leaf crown)
SHIRUYEH_KING = dict(SHIRUYEH, crown_h=1.3, jewel="#b8121c", jewel2="#1e6a46")
SHIRUYEH_MAN = dict(REBEL, plume="#1e5a3a", cuff="#2a4a3a", trim="#2a4a3a")
KHOSROW_PRISONER = dict(KHOSROW_OLD, head="none", cloak=None)
SHIRIN_MOURNING = dict(SHIRIN, scarf_col="#1a181e", scarf_edge="#4a4a56", leaf_crown=False, col="#2e2c34", col2="#1c1a22", sash="#3a3842",
                       trim="#4a4a56", cuff="#4a4a56", braid_tie="#4a4a56")
SHIRIN_FINEST = dict(SHIRIN, scarf_col="#f8f4ec", scarf_edge="#e0b040", col="#f8f4ec", col2="#d8ccb4", pattern="brocade", sash="#e0b040",
                     trim="#e0b040", cuff="#e0b040")
