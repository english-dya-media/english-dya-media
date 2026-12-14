# Looks of this series' characters, made with chars.spec() (see babak/cast.py for examples). Keep a look fixed once
# a part with it is published.
from chars import spec

# the girl (12, parts 1-2): a child rig (kind "boy") with a woman's lashes, two dark braids over the chest from under a cream scarf with a
# blue edge, a blue dress (patched from part 2, when she becomes the stepmother's servant), kind dark eyes
GIRL = spec(kind="boy", skin="light", hair="none", hair_col="#140c08", hair_hi="#4a3426", beard=None, head="scarf", scarf_col="#f4eee2",
            scarf_edge="#3a6ab8", braids=True, braid_tie="#3a6ab8", lashes=True, garment="dress", col="#3a6ab8", col2="#244a86",
            pattern="plain", hs=1.08, bs=0.64, belt=None, cuff="#f4eee2", trim="#f4eee2", boots="#5a3a22", iris="#3a2414")
GIRL_PATCHED = dict(GIRL, patches=True, patch="#8aa6d0", patch2="#b88a5a", col="#3a62a8", col2="#22427a")
# the girl at 16 (the hook of part 1; parts 3-5; part 2 from the windy day on as GIRL_16, without the moon): the same colours on a young woman, the patched dress, the silver crescent moon on her
# forehead and the small star on her chin (spec moon=True; pose moon 0..1 sets their light)
GIRL_MOON = spec(kind="woman", skin="light", hair="none", hair_col="#140c08", hair_hi="#4a3426", beard=None, head="scarf", scarf_col="#f4eee2",
                 scarf_edge="#3a6ab8", braids=True, braid_tie="#3a6ab8", garment="dress", col="#3a62a8", col2="#22427a", pattern="plain",
                 patches=True, patch="#8aa6d0", patch2="#b88a5a", hs=0.95, bs=0.92, build=0.9, belt=None, cuff="#f4eee2", trim="#f4eee2",
                 boots="#5a3a22", iris="#3a2414", moon=True, star=True)

# the girl at 16 before the moon (part 2 from the windy day on, part 3 until the white water): the same look without the moon and star
GIRL_16 = dict(GIRL_MOON, moon=False, star=False)

# her mother (part 1): gentle, a sage-green scarf, a warm brown dress, amber eyes (the yellow cow has the same eyes)
MOTHER = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#5e7a4e", scarf_edge="#ead9a6", garment="dress",
              col="#8a5a36", col2="#5e3c22", pattern="plain", hs=0.95, bs=0.95, belt=None, sash="#c8a050", cuff="#ead9a6", trim="#ead9a6",
              boots="#3a2416", iris="#b0701e")
MOTHER_EYES = "#b0701e"

# her father: a quiet weaver, a short beard, a felt cap, a faded blue-grey robe
FATHER = spec(kind="man", skin="tan", hair="short", hair_col="#2a1a10", beard="short", beard_col="#2a1a10", head="cap", head_col="#7a6a54",
              garment="robe", col="#5a6a7a", col2="#3a4652", pattern="plain", belt="#3a2a1a", buckle=False, sash=None, cuff="#9aa4ae",
              trim="#9aa4ae", trousers="#3a3430", boots="#2a1a10", iris="#3a2a1a", build=0.98)

# Molla Baji, the girls' teacher (then the stepmother): a sweet smile and sharp green eyes, a purple scarf with a gold edge, a rich plum
# dress, gold sash and trim, three gold bangles on each wrist (spec bangles)
MOLLA_BAJI = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#5a2a72", scarf_edge="#e0b84a", garment="dress",
                  col="#7a2e5a", col2="#4e1a3a", pattern="brocade", hs=0.95, bs=0.95, build=1.05, belt=None, sash="#e0b84a", cuff="#e0b84a",
                  trim="#e0b84a", boots="#3a1a2a", iris="#4f8a2a", bangles="#e8c050", brow_k=0.85)
# the wedding (part 1): a white scarf with a gold edge and a diadem over the same dress
MOLLA_BAJI_BRIDE = dict(MOLLA_BAJI, scarf_col="#f8f4ec", scarf_edge="#e0b84a", diadem=True)

# her daughter, the stepsister: a spoiled child, a pink scarf with silver coins on its edge, an orange brocade dress, her mother's green eyes
STEPSISTER = spec(kind="boy", skin="light", hair="none", hair_col="#2a1a10", beard=None, head="scarf", scarf_col="#e05a8a", scarf_edge="#f6d44a",
                  coins=True, lashes=True, garment="dress", col="#e8862a", col2="#b0601a", pattern="brocade", hs=1.1, bs=0.62, belt=None,
                  cuff="#f6d44a", trim="#f6d44a", boots="#8a2a2a", iris="#4f8a2a")

# the old she-div at the bottom of the well (part 3): huge and stooped, a mossy grey-green hide (skin "div_old"), a wild tangle of grey hair
# (hair "wild"; pose pearls 0..1 sets pearls shining in it), two small horns in the hair, pointed ears, a big nose, heavy grey brows, amber eyes,
# a single big tooth (one_tooth), long yellowish nails (nails), a ragged old dress of faded indigo with a patch, bare clawed feet (div=True).
# Draw her ~1.5x the girl's scale.
OLD_DIV = spec(kind="woman", skin="div_old", hair="wild", hair_col="#bdb9b0", hair_hi="#efede6", beard=None, head="horns", horn_k=0.62,
               horn_cols=("#e6dcc0", "#b4a684", "#8a7a5a"), garment="dress", col="#4a4866", col2="#2e2c44", pattern="plain", rags=True,
               patch="#8a6a4a", div=True, div_fur=False, tusks=False, one_tooth=True, nails=True, wrinkles=True, build=1.3, hs=1.22, bs=1.0,
               belt=None, sash="#6a4a3a", cuff="#2e2c44", trim="#6a6888", iris="#e09a2a", brow_k=1.8, fur_col="#5a5a50")

# girls at the maktab
CLASSMATE_A = spec(kind="boy", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#3a7a5a", scarf_edge="#f0d890", garment="dress",
                   col="#c8683a", col2="#94461e", pattern="plain", lashes=True, hs=1.08, bs=0.62, belt=None, cuff="#f0d890", trim="#f0d890",
                   iris="#2a170c")
CLASSMATE_B = spec(kind="boy", skin="olive", hair="none", beard=None, head="scarf", scarf_col="#2a3a7a", scarf_edge="#e8c8d8", garment="dress",
                   col="#8a3a5a", col2="#5e223a", pattern="plain", lashes=True, hs=1.08, bs=0.6, belt=None, cuff="#e8c8d8", trim="#e8c8d8",
                   iris="#2a170c")
CLASSMATE_C = spec(kind="boy", skin="light", hair="none", beard=None, head="scarf", scarf_col="#e8dcc0", scarf_edge="#7a5aa0", garment="dress",
                   col="#4a7a6a", col2="#2e5446", pattern="plain", lashes=True, hs=1.08, bs=0.61, belt=None, cuff="#e8dcc0", trim="#e8dcc0",
                   iris="#2a170c")

# the stepsister at 16 (part 4 on): the child's colours on a young woman: the pink scarf with silver coins on its edge, the orange brocade dress,
# her mother's green eyes, a pout (low brows)
STEPSISTER_16 = spec(kind="woman", skin="light", hair="none", hair_col="#2a1a10", beard=None, head="scarf", scarf_col="#e05a8a", scarf_edge="#f6d44a",
                     coins=True, garment="dress", col="#e8862a", col2="#b0601a", pattern="brocade", hs=0.97, bs=0.9, build=0.95, belt=None,
                     cuff="#f6d44a", trim="#f6d44a", boots="#8a2a2a", iris="#4f8a2a", brow_k=1.1)
# after the yellow water: the donkey's tail on her forehead (chars spec donkey_tail; pose tail 0..1, tail_wag)
STEPSISTER_TAIL = dict(STEPSISTER_16, donkey_tail=True)
# the festival (part 4 end, part 5): her best dress, a long rose veil (pulled down with pose veil: the tail still hangs out under it)
STEPSISTER_FEST = dict(STEPSISTER_TAIL, scarf_col="#f07aa8", scarf_edge="#ffe070", col="#d8402a", col2="#9a2a1a", trim="#ffe070", cuff="#ffe070")
# Molla Baji dressed for the king's festival: her gold diadem over the purple scarf
MOLLA_BAJI_FEST = dict(MOLLA_BAJI, diadem=True)

# ---- part 5
# the girl at the festival (from the jar under the tree): a dress like the night sky sprinkled with silver stars (chars pattern "stars"), a
# fine white silk scarf with a gold edge pushed back so the moon shows, gold ties on her braids, the golden shoes (boots)
GIRL_GOWN = dict(GIRL_MOON, scarf_col="#f6f6fc", scarf_edge="#e0c060", col="#1e2c6a", col2="#121a48", pattern="stars", star_col="#e8eeff",
                 patches=False, braid_tie="#e0c060", cuff="#e0c060", trim="#e0c060", boots="#e8b83a")
# the bride: white and gold, a crown of small gold leaves over the scarf, the moon on her forehead
GIRL_BRIDE = dict(GIRL_GOWN, scarf_col="#fbf8f0", scarf_edge="#e0b84a", col="#f6f2ea", col2="#d8ccb4", pattern="brocade", leaf_crown=True)
# the king's son: young and kind, a light beard, a low gold crown with green stones, a green brocade robe with gold, a dark green cloak
PRINCE = spec(kind="man", skin="light", hair="short", hair_col="#1a120c", beard="light", beard_col="#1a120c", head="crown", crown_h=0.7,
              jewel="#1e8a5a", jewel2="#1e8a5a", garment="robe", col="#1e6a4a", col2="#0e4a30", pattern="brocade", cloak="#103a2a",
              cloak2="#082a1e", cloak_hi="#e0b84a", belt=None, sash="#e0b84a", cuff="#f0d48a", trim="#f0d48a", iris="#2a1a10", boots="#3a2414")
# the queen, his mother: dignified, a deep green scarf with a gold edge under a crown of gold leaves, a teal brocade dress, a few lines on her face
QUEEN = spec(kind="woman", skin="light", hair="none", hair_col="#5a4a3e", beard=None, head="scarf", scarf_col="#1e5a4a", scarf_edge="#e0b84a",
             leaf_crown=True, garment="dress", col="#2a6a5a", col2="#164a3e", pattern="brocade", hs=0.95, bs=0.97, build=1.05, belt=None,
             sash="#e0b84a", cuff="#e0b84a", trim="#e0b84a", iris="#3a2a1a", wrinkles=True, brow_k=0.9)
# the queen's maid, who carries the shoe on a cushion
MAID = spec(kind="woman", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#e8dcc0", scarf_edge="#2a6a5a", garment="dress",
            col="#7aa0b8", col2="#4a7088", pattern="plain", hs=0.95, bs=0.93, belt=None, cuff="#e8dcc0", trim="#e8dcc0", iris="#2a170c")
# women and girls at the king's festival and the wedding
FEST_A = spec(kind="woman", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#c83a5a", scarf_edge="#f0d890", garment="dress",
              col="#e08a3a", col2="#a85a1a", pattern="brocade", hs=0.95, bs=0.94, belt=None, cuff="#f0d890", trim="#f0d890", iris="#2a170c")
FEST_B = spec(kind="woman", skin="olive", hair="none", beard=None, head="scarf", scarf_col="#2a4a8a", scarf_edge="#e8c8d8", garment="dress",
              col="#8a3a6a", col2="#5e2246", pattern="plain", hs=0.95, bs=0.92, belt=None, cuff="#e8c8d8", trim="#e8c8d8", iris="#2a170c")
FEST_C = spec(kind="woman", skin="light", hair="none", beard=None, head="scarf", scarf_col="#f0e6c8", scarf_edge="#3a8a6a", garment="dress",
              col="#3a8a6a", col2="#1e5a44", pattern="brocade", hs=0.95, bs=0.95, belt=None, cuff="#f0e6c8", trim="#f0e6c8", iris="#2a170c")
FEST_D = spec(kind="woman", skin="tan", hair="none", beard=None, head="scarf", scarf_col="#7a3aa0", scarf_edge="#f6d44a", garment="dress",
              col="#d8b84a", col2="#a8882a", pattern="plain", hs=0.95, bs=0.93, belt=None, cuff="#f6d44a", trim="#f6d44a", iris="#2a170c")
# a girl of the town who tries the shoe (it is too big for her)
TOWN_GIRL = spec(kind="woman", skin="olive", hair="none", beard=None, head="scarf", scarf_col="#e8a03a", scarf_edge="#7a2a2a", garment="dress",
                 col="#a83a3a", col2="#7a2020", pattern="plain", hs=0.97, bs=0.9, build=0.92, belt=None, cuff="#e8a03a", trim="#e8a03a", iris="#2a170c")
