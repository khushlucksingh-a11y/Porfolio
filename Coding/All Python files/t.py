import turtle
color = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "gold", "cyan", "magenta", "brown", "black", "white", "gray", "violet", "indigo", "lime", "teal", "navy", "maroon", "olive", "coral", "turquoise", "peach", "lavender", "silver", "plum", "beige", "mint", "pearl", "charcoal", "crimson", "fuchsia", "azure", "sienna", "tan", "apricot", "emerald", "ruby", "topaz", "amethyst", "jade", "onyx", "obsidian", "quartz", "sapphire", "tanzanite", "zircon", "citrine", "peridot", "garnet", "aquamarine", "bloodstone", "malachite", "moonstone", "tourmaline", "turquoise", "lapis lazuli", "jasper", "agate", "carnelian", "chalcedony", "serpentine", "rhodochrosite", "sunstone", "zincite", "spessartine", "dioptase", "kunzite", "morganite", "spodumene", "variscite", "wulfenite", "vanadinite", "azurite", "pyrite", "hematite", "magnetite", "galena", "sphalerite", "chalcopyrite", "copper", "silver", "platinum", "palladium", "rhodium", "iridium", "osmium", "tantalum", "niobium", "tungsten", "molybdenum", "zirconium", "hafnium", "rhenium", "technetium", "promethium", "neodymium", "samarium", "europium", "gadolinium", "terbium", "dysprosium", "holmium", "erbium", "thulium", "ytterbium", "lutetium", "lanthanum", "cerium", "praseodymium", "scandium", "yttrium", "titanium", "vanadium", "chromium", "manganese", "iron", "cobalt", "nickel", "zinc", "gallium", "germanium", "arsenic", "selenium", "bromine", "krypton", "rubidium", "strontium", "ruthenium", "cadmium", "indium", "tin", "antimony", "tellurium", "iodine", "xenon", "cesium", "barium"]

t = turtle.Turtle()
for c in color:
    t.color(c)
    for i in range(1005):
        t.forward(40)
        t.right(14)
turtle.done()