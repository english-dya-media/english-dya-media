# Looks of this series' characters, made with chars.spec() (see babak/cast.py for examples). Keep a look fixed once
# a part with it is published.
from chars import spec

# Hasan Kachal: a lazy, cheeky youth with a big round shiny bald head (hair "bald": three stray hairs on top, pose shine=0..1 a gleam),
# a round young face (kind "boy"), a faded ochre tunic with patches, a rope belt, old shoes.
HASAN = spec(kind="boy", skin="light", hair="bald", hair_col="#2a1a10", beard=None, head="none", garment="tunic", col="#b08a4a", col2="#7a5c2c",
             pattern="plain", patches=True, patch="#6a86a6", patch2="#a8563a", hs=1.1, bs=0.86, belt="#8a7450", buckle=False,
             cuff="#8a6a3a", trim="#8a6a3a", trousers="#5a4a3a", boots="#3a2a1c", iris="#3a2414")

# his mother: a poor old widow, a faded plum scarf with a patch, a brown dress with patches
MOTHER = spec(kind="woman", skin="old", hair="none", hair_col="#bdb6ad", beard=None, head="scarf", scarf_col="#6a4a62", scarf_edge="#a8907a",
              scarf_patch="#8a7a52", wrinkles=True, garment="dress", col="#7a5a40", col2="#54402c", pattern="plain", patches=True,
              patch="#9a8a62", patch2="#5a6a7a", hs=0.95, bs=0.86, belt=None, sash="#8a6a48", cuff="#8a7a62", trim="#a8907a", boots="#2a2018",
              iris="#3a2a1a", build=0.92)

# the div: huge, hairy, dusky blue hide (skin "div"), two ivory horns, tusks, pointed ears, yellow eyes, a shaggy brown mane and beard, a fur
# mat on the chest, a spotted loincloth, fur cuffs, bare feet with claws (div=True). Draw him ~2.3x Hasan's scale.
DIV = spec(kind="man", skin="div", hair="long_curly", hair_col="#3a2414", hair_hi="#5e3c1e", beard=None, head="horns",
           garment="div", col="#6a7fb0", col2="#4a5c8c", pattern="plain", div=True, fur_col="#3a2414", cloth="#c99a3c", cloth_spot="#4a2a12",
           build=1.45, hs=1.3, bs=1.0, belt="#4a2c14", buckle=False, cuff="#3a2414", trim="#3a2414", trousers="#6a7fb0", boots="#6a7fb0",
           iris="#e8b020", brow_k=1.5)

# Chehel Gis (part 3 on), the king's daughter held in the div's tower: black hair parted in the middle with a gold forehead chain and a ruby drop,
# forty long braids (hair "braids40": plaits down her back to below the knees and three over each shoulder, gold ties), a red dress with small
# gold diamonds, gold trim and sash, red slippers
CHEHEL_GIS = spec(kind="woman", skin="light", hair="braids40", hair_col="#16100e", hair_hi="#5a4a44", beard=None, head="none", garment="dress",
                  col="#b8222a", col2="#7a121a", pattern="brocade", hs=0.98, bs=0.86, build=0.9, belt=None, sash="#d8a64a", cuff="#e8b84e",
                  trim="#e8b84e", boots="#8a1a1e", iris="#3a2414", braid_tie="#e8b84e", circlet="#e8b84e", jewel="#c4202a")

# villagers (part 1: neighbours in the lane)
NEIGHBOUR_W = spec(kind="woman", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#2f5a5a", scarf_edge="#d8c8a0", garment="dress",
                   col="#8a3a2a", col2="#5a2418", pattern="plain", hs=0.95, bs=0.95, belt=None, cuff="#d8c8a0", trim="#d8c8a0")
NEIGHBOUR_M = spec(kind="old", skin="olive", hair="short", hair_col="#bdb6ad", beard="white", head="cap", head_col="#6a5a44", garment="robe",
                   col="#4a5a3a", col2="#2e3a24", pattern="plain", belt="#3a2414", buckle=False, cuff="#7a6a50", trim="#7a6a50")

# part 4: the king, Chehel Gis's father: round and jolly, a white beard, a tall gold crown with rubies, a crimson robe with gold, a blue cloak
KING = spec(kind="old", skin="light", hair="short", hair_col="#e8e2d8", beard="white", head="crown", crown_h=1.5, jewel="#c4202a", jewel2="#1c4aa8",
            garment="robe", col="#a8202a", col2="#6a1018", pattern="brocade", cloak="#1e3a7a", cloak2="#12244e", cloak_hi="#e0b850", belt=None,
            sash="#e0b850", cuff="#f0d48a", trim="#f0d48a", iris="#3a2a1a", build=1.38, hs=1.0, bs=0.98)
# the wedding: Chehel Gis with a white veil and a gold band over her braids; Hasan in a new blue tunic with a gold sash (still bald)
CHEHEL_GIS_BRIDE = dict(CHEHEL_GIS, head="scarf", scarf_col="#f8f4ec", scarf_edge="#e8b84e", diadem=True)
HASAN_GROOM = dict(HASAN, col="#2a5a9a", col2="#1a3a6a", patches=False, sash="#e8b84e", belt=None, cuff="#e8b84e", trim="#e8b84e",
                   trousers="#2a2a3a", boots="#5a2a1a")
