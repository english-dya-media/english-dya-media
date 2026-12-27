"""The quiz of every story. Key = number of the 3D clip (2 = 27 Dec 2026, one a day).
q = question in two lines (also spoken), a = three answers, k = which one is right (0, 1, 2), w = why, shown and spoken, seg = part of the film (seconds) that plays behind the answer, or a list of parts; (t, t, h) holds the picture at t for h seconds. say = {written: spoken}, only for this story."""
SAY = {'geogrid': '[geogrid](/ʤˈiOɡɹˌɪd/)'}                                      # words the voice does not know, with their sounds
Q = {
    3: dict(q=('A pit beside a building.', 'What goes in first?'), a=('Steel struts', 'Concrete walls', 'The base slab'), k=1,
            w='The walls go in from the surface, before any digging. The struts follow, level by level.', seg=[(14.2, 16.4), (17.3, 20.15), (22.2, 22.2, 2.)]),
    4: dict(q=('This wall carries a road.', 'What is it made of?'), a=('Solid concrete', 'Steel beams', 'Mostly soil'), k=2,
            w='Layers of geogrid lock the soil into one heavy block. The panels are only the skin.', seg=(13.2, 20.0)),
    5: dict(q=('Load lands on a pile.', 'What works first?'), a=('The tip', 'Friction on its sides', 'Both at once'), k=1,
            w='Friction wakes up after a few millimeters. The tip needs much more movement.', seg=(19.0, 24.3)),
}
