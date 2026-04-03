"""Data models for flavor recommendations."""

# Define chocolate flavor notes and their corresponding recommendations
FLAVOR_NOTES = {
    "hazelnut": {
        "name": "Hazelnut",
        "description": "Creamy and buttery with nutty undertones",
        "cigars": [
            {
                "name": "Davidoff Classic",
                "strength": "Mild to Medium",
                "notes": "Smooth, creamy, with subtle nutty flavors"
            },
            {
                "name": "Cohiba Siglo VI",
                "strength": "Medium",
                "notes": "Rich, balanced with toasted hazelnut notes"
            },
            {
                "name": "Montecristo No. 2",
                "strength": "Medium+",
                "notes": "Complex with creamy and nutty characteristics"
            }
        ],
        "alcohol": [
            {
                "name": "Ron Zacapa 23 Year",
                "type": "Rum",
                "notes": "The vanilla, oak, and caramel notes in aged rum create a seamless bridge with hazelnut chocolate. The rum's warmth amplifies the chocolate's nuttiness while adding layers of complexity. Serve neat or with a single ice cube to let flavors meld."
            },
            {
                "name": "Glenmorangie The Original",
                "type": "Whisky",
                "notes": "This Highland single malt's honey and orchard fruit notes intertwine beautifully with hazelnut's buttery sweetness. The whisky's smoothness prevents overpowering the delicate chocolate, creating a balanced, sophisticated experience. Best served neat at room temperature."
            },
            {
                "name": "Hennessy VSOP Privilege",
                "type": "Brandy",
                "notes": "Cognac's fruity undertones and toasted oak complement hazelnut's depth. The brandy's richness elevates the chocolate's creamy texture while its drying finish prevents sweetness fatigue. Serve in a snifter to warm gently in your hands."
            }
        ]
    },
    "cherry": {
        "name": "Cherry",
        "description": "Tart and fruity with dark berry sweetness",
        "cigars": [
            {
                "name": "Arturo Fuente Opus X",
                "strength": "Full",
                "notes": "Complex cherry and fruit notes with spice"
            },
            {
                "name": "Padron 1964 Maduro",
                "strength": "Full",
                "notes": "Sweet cherry with dark chocolate undertones"
            },
            {
                "name": "Oliva V Melanio",
                "strength": "Medium+",
                "notes": "Rich cherry with toasted notes"
            }
        ],
        "alcohol": [
            {
                "name": "Maker's Mark",
                "type": "Bourbon",
                "notes": "Bourbon's natural cherry and vanilla undertones echo the chocolate's tartness while its oak backbone provides structure. The whiskey's soft finish complements cherry's bright acidity without overwhelming. Pair with dark cherry chocolate for maximum synergy."
            },
            {
                "name": "Sandeman Tawny Port",
                "type": "Port Wine",
                "notes": "Tawny Port's oxidized fruit and nutty character create a natural affinity with cherry chocolate. Both share berry sweetness and complexity. The wine's slight drying finish balances the chocolate's richness. Serve at room temperature for best flavor integration."
            },
            {
                "name": "Luxardo Maraschino",
                "type": "Liqueur",
                "notes": "This cherry liqueur is a direct flavor match—cherry meets cherry. However, the Luxardo's sophisticated herbal complexity and higher alcohol content add depth beyond simple sweetness. The result is an elevated, almost elegant pairing. Use sparingly to avoid oversweetness."
            }
        ]
    },
    "caramel": {
        "name": "Caramel",
        "description": "Sweet and toasted with butterscotch notes",
        "cigars": [
            {
                "name": "Ashton Cabinet Selection",
                "strength": "Medium",
                "notes": "Smooth with caramel sweetness"
            },
            {
                "name": "Rocky Patel Vintage 1990",
                "strength": "Medium",
                "notes": "Rich caramel and toasted flavors"
            },
            {
                "name": "Macadamia Nut Pairing",
                "strength": "Mild+",
                "notes": "Sweet caramel with creamy oak"
            }
        ],
        "alcohol": [
            {
                "name": "Smirnoff Caramel Vodka",
                "type": "Vodka",
                "notes": "Vodka's neutral base allows caramel chocolate's toasted, buttery qualities to take center stage while adding subtle sweetness. The alcohol's clean burn enhances the chocolate without competing. Perfect for those who prefer spirits that enhance rather than dominate."
            },
            {
                "name": "Jameson Irish Whiskey",
                "type": "Irish Whiskey",
                "notes": "Irish whiskey's smooth, creamy character mirrors caramel chocolate's mouthfeel. Notes of vanilla and honey amplify the chocolate's butterscotch undertones. The whiskey's warmth creates a cozy, indulgent sensation. Serve neat or with a splash of water."
            },
            {
                "name": "E&J VSOP Brandy",
                "type": "Brandy",
                "notes": "This budget-friendly brandy offers surprising complexity—oak, dried fruit, and caramel notes interplay with chocolate's sweetness. The brandy's drying tannins prevent the pairing from becoming cloying. An excellent value option that punches above its price point."
            }
        ]
    },
    "vanilla": {
        "name": "Vanilla",
        "description": "Sweet and creamy with subtle spice",
        "cigars": [
            {
                "name": "Romeo y Julieta Churchill",
                "strength": "Medium",
                "notes": "Creamy vanilla with floral hints"
            },
            {
                "name": "Macanudo Portofino",
                "strength": "Mild",
                "notes": "Smooth vanilla and cream"
            },
            {
                "name": "CAO Gold",
                "strength": "Mild+",
                "notes": "Sweet vanilla with cedar notes"
            }
        ],
        "alcohol": [
            {
                "name": "Jack Daniel's Vanilla Whiskey",
                "type": "Bourbon",
                "notes": "The honey infusion creates an almost supernatural connection with vanilla chocolate. The whiskey's wood smoke adds sophistication while the honey provides sweetness and creaminess. The result feels naturally meant to be. Serve neat at room temperature."
            },
            {
                "name": "Ron Zacapa 23 Year",
                "type": "Rum",
                "notes": "Aged rum's vanilla, spice, and caramel notes layer beautifully with vanilla chocolate's creamy profile. The rum adds warmth and complexity while echoing the chocolate's vanilla notes. A harmonious pairing that feels greater than the sum of its parts."
            },
            {
                "name": "RumChata",
                "type": "Liqueur",
                "notes": "This Caribbean cream liqueur brings cinnamon, vanilla, and creamy coconut to vanilla chocolate. The creamy texture mirrors chocolate's mouthfeel while spice adds intrigue. Serve chilled or over ice for a dessert-like experience that never feels heavy."
            }
        ]
    },
    "espresso": {
        "name": "Espresso",
        "description": "Bold and bitter with rich coffee flavors",
        "cigars": [
            {
                "name": "La Palina Goldie",
                "strength": "Full",
                "notes": "Bold with coffee and chocolate notes"
            },
            {
                "name": "Joya de Nicaragua",
                "strength": "Full",
                "notes": "Rich coffee and spice"
            },
            {
                "name": "Gran Habano #5",
                "strength": "Medium+",
                "notes": "Bold coffee notes with sweetness"
            }
        ],
        "alcohol": [
            {
                "name": "Diageo Coffee Espresso Vodka",
                "type": "Cocktail Spirit",
                "notes": "This coffee vodka is a natural match—coffee meets coffee-flavored chocolate. The spirit's bitterness echoes the chocolate's roasted notes while vodka's clean burn adds focus. Best served as a chilled shot alongside dark espresso chocolate."
            },
            {
                "name": "Bacardi Black Rum",
                "type": "Dark Rum",
                "notes": "Dark rum's molasses sweetness and oak aging create tasting notes that mirror espresso chocolate's depth. The rum's richness doesn't overpower the chocolate but rather creates a duet of bold, complex flavors. Serve neat to appreciate both spirits fully."
            },
            {
                "name": "Bulleit Bourbon",
                "type": "Whiskey",
                "notes": "High-rye bourbon offers spice and wood that cut through espresso chocolate's intensity. The bourbon's peppery finish contrasts with coffee's bitterness, creating dynamic tension. The pairing feels sophisticated and adult. Serve neat with one large ice cube."
            }
        ]
    },
    "mint": {
        "name": "Mint",
        "description": "Cool and fresh with herbal notes",
        "cigars": [
            {
                "name": "Partagás Black Label",
                "strength": "Medium",
                "notes": "Herbal notes with subtle mint"
            },
            {
                "name": "H. Upmann Royal",
                "strength": "Mild+",
                "notes": "Smooth with herbal undertones"
            },
            {
                "name": "Vegas Robaina Famosos",
                "strength": "Medium",
                "notes": "Balanced with fresh herb notes"
            }
        ],
        "alcohol": [
            {
                "name": "Bols Crème de Menthe",
                "type": "Liqueur",
                "notes": "This mint liqueur amplifies chocolate's herbal undertones while its cooling sensation refreshes the palate between sips. The liqueur's sweetness balances mint chocolate's bite. The combination feels light, refreshing, and sophisticated. Serve chilled as an after-dinner treat."
            },
            {
                "name": "Bacardi Light Rum (Mojito)",
                "type": "White Rum",
                "notes": "Light rum's subtle vanilla and citrus allow mint chocolate's herbal character to shine. The rum adds warmth without overwhelming. Together they create a fresh, summery experience. Consider adding fresh mint leaves to the experience for enhanced aromatics."
            },
            {
                "name": "Don Julio Blanco Tequila",
                "type": "Tequila",
                "notes": "Tequila's agave earthiness creates an unexpected but delightful counterpoint to mint chocolate. The spirit's geometric structure contrasts with chocolate's creaminess. The herbal qualities of both create a natural affinity. Serve neat to taste both components clearly."
            }
        ]
    },
    "granola": {
        "name": "Granola",
        "description": "Crunchy, toasty with oats and honey",
        "cigars": [
            {
                "name": "Rocky Patel Vintage 1990",
                "strength": "Medium",
                "notes": "Toasted grain and honey sweetness"
            },
            {
                "name": "Macanudo Gold",
                "strength": "Mild",
                "notes": "Smooth with oat and cereal notes"
            },
            {
                "name": "Ashton Cabinet Selection",
                "strength": "Medium",
                "notes": "Creamy with toasted grain undertones"
            }
        ],
        "alcohol": [
            {
                "name": "Jack Daniel's Honey",
                "type": "Bourbon",
                "notes": "Honey whiskey's golden sweetness and grainy character echo granola's oats and toasted notes. The bourbon adds sophisticated warmth while the honey creates an almost breakfast-like comfort. The pairing feels homey yet refined. Serve neat for best appreciation."
            },
            {
                "name": "Baileys Irish Cream",
                "type": "Liqueur",
                "notes": "Baileys' creamy, malty character mimics granola's textural crunch while adding richness. The liqueur's chocolate base creates harmony with the primary ingredient. Together they feel indulgent and dessert-like. Serve chilled over ice or as a smooth shot."
            },
            {
                "name": "Stella Artois",
                "type": "Pilsner",
                "notes": "This classic pilsner's grain forward character and subtle hop bitterness mirror granola's toasted grain and slight nuttiness. Beer provides a lighter, refreshing alternative to spirits while maintaining flavor synergy. Perfect for casual, daytime enjoyment with chocolate."
            }
        ]
    },
    "peppermint": {
        "name": "Peppermint",
        "description": "Bold, cool mint with a peppery kick",
        "cigars": [
            {
                "name": "CAO Black",
                "strength": "Medium+",
                "notes": "Spice notes harmonize with peppermint bite"
            },
            {
                "name": "Oliva Serie G",
                "strength": "Medium",
                "notes": "Peppery spice with cooling mint"
            },
            {
                "name": "Montecristo Classic",
                "strength": "Medium",
                "notes": "Balanced spice and herbal notes"
            }
        ],
        "alcohol": [
            {
                "name": "Rumple Minze Peppermint Schnapps",
                "type": "Schnapps",
                "notes": "This intense peppermint spirit creates a cooling burst that enlivens peppermint chocolate's spicy bite. The schnapps' high alcohol content provides burn and intensity. The pairing is bold and unapologetic—perfect for those who want mint to dominate. Serve as a chilled shot."
            },
            {
                "name": "Baileys Irish Cream",
                "type": "Liqueur",
                "notes": "Irish cream's malty sweetness provides a creamy backdrop for peppermint's peppery kick. The contrast between smooth cream and sharp mint creates dynamic tasting. Neither overwhelms the other; instead they dance together. Serve chilled for smoothness."
            },
            {
                "name": "Captain Morgan Spiced Rum",
                "type": "Spiced Rum",
                "notes": "The spice profile—cinnamon, nutmeg, clove—interacts complexly with peppermint's herbal bite. The warmth contrasts with mint's cool sensation. Vanilla notes in the rum add smoothness to what could be a harsh pairing. Serve neat or with a splash of water."
            }
        ]
    },
    "almond": {
        "name": "Almond",
        "description": "Nutty, slightly bitter with marzipan sweetness",
        "cigars": [
            {
                "name": "Davidoff Limited Edition",
                "strength": "Medium",
                "notes": "Creamy almond with subtle spice"
            },
            {
                "name": "Padron 1964 Natural",
                "strength": "Medium",
                "notes": "Nutty character with smooth finish"
            },
            {
                "name": "Arturo Fuente Fuente Fuente",
                "strength": "Medium+",
                "notes": "Complex nut notes with depth"
            }
        ],
        "alcohol": [
            {
                "name": "Disaronno Amaretto",
                "type": "Liqueur",
                "notes": "Amaretto's apricot stone and almond notes create liquid poetry with almond chocolate. The liqueur's silky texture mirrors the chocolate's creaminess. Both share subtle bitterness and nuttiness. A classic pairing that feels timeless and elegant. Serve neat or over ice."
            },
            {
                "name": "Hennessy VSOP with Regan's Bitters",
                "type": "Brandy",
                "notes": "Fine cognac provides oak and dried fruit that complement almond's subtle bitterness. Aromatic bitters add herbal complexity. The combination feels sophisticated and refined—like sipping at a Parisian café. Serve in a snifter to warm gently."
            },
            {
                "name": "Frangelico Hazelnut Liqueur",
                "type": "Liqueur",
                "notes": "Hazelnut and almond are cousins in flavor—both nutty, both slightly bitter-sweet. Frangelico's herbal complexity and cocoa undertones add depth. The pairing showcases how similar nuts can create harmony. Serve chilled as an after-dinner digestif."
            }
        ]
    },
    "orange": {
        "name": "Orange",
        "description": "Bright, citrus with deep sweetness",
        "cigars": [
            {
                "name": "Cohiba Siglo II",
                "strength": "Medium",
                "notes": "Citrus brightness with balanced spice"
            },
            {
                "name": "Romeo y Julieta Reserva Real",
                "strength": "Medium+",
                "notes": "Orange zest and oak complexity"
            },
            {
                "name": "San Cristobal Elegancia",
                "strength": "Medium",
                "notes": "Smooth citrus with creamy finish"
            }
        ],
        "alcohol": [
            {
                "name": "Grand Marnier",
                "type": "Orange Liqueur",
                "notes": "Grand Marnier's burnt orange and vanilla notes create a sophisticated dance with orange chocolate. The liqueur's citrus brightness cuts through richness while cognac base adds depth. The pairing feels celebratory and refined—perfect for special occasions. Serve neat in a small glass."
            },
            {
                "name": "Courvoisier VSOP",
                "type": "Cognac",
                "notes": "This premium cognac's dried fruit, oak, and subtle citrus notes enhance orange chocolate's brightness. The spirit's complexity doesn't overshadow chocolate but rather elevates it. An expensive choice, but one that rewards appreciation. Serve at room temperature in a snifter."
            },
            {
                "name": "Bacardi Añejo",
                "type": "Premium Rum",
                "notes": "Aged rum's tropical notes—mango, coconut, vanilla—create an exotic counterpoint to orange chocolate. The pairing evokes Caribbean sunsets. The rum's smoothness balances orange's tartness. Serve over a single large ice cube to allow flavor unfolding."
            }
        ]
    },
    "dark": {
        "name": "Cashew",
        "description": "Buttery, smooth with subtle sweetness",
        "cigars": [
            {
                "name": "Ashton Prime Minister",
                "strength": "Medium",
                "notes": "Creamy cashew with oak undertones"
            },
            {
                "name": "Davidoff Aniversario",
                "strength": "Medium+",
                "notes": "Buttery smooth with nutty richness"
            },
            {
                "name": "Cohiba Robusto",
                "strength": "Medium",
                "notes": "Balanced creaminess with cashew notes"
            }
        ],
        "alcohol": [
            {
                "name": "Frangelico (Nutty Alternative)",
                "type": "Liqueur",
                "notes": "Hazelnut and almond in Frangelico echo the cashew profile while herbs add intrigue. The liqueur's cocoa undertones deepen chocolate's already rich character. Style-wise, it adds lightness crucial to preventing overwhelming sweetness. Serve chilled as a sophisticated digestif."
            },
            {
                "name": "Diplomatico Reserva Exclusiva",
                "type": "Premium Rum",
                "notes": "This Venezuelan masterpiece offers vanilla, oak, and subtle spice that amplify cashew's buttery smoothness. The rum's richness and depth elevate the chocolate experience. Both share creamy, luxurious character. Serve neat at room temperature to appreciate complexity."
            },
            {
                "name": "Woodford Reserve Bourbon",
                "type": "Bourbon",
                "notes": "This premium bourbon's complex grain bill yields vanilla, caramel, and oak that frame cashew's buttery character perfectly. The drying finish prevents sweetness buildup. The pairing feels upscale and intentional. Serve neat with a single ice cube to chill slightly."
            }
        ]
    },
    "honey": {
        "name": "Honey",
        "description": "Smooth and sweet with warm spice",
        "cigars": [
            {
                "name": "Avo Uvezian",
                "strength": "Medium",
                "notes": "Smooth with honey sweetness"
            },
            {
                "name": "CAO Brazilia",
                "strength": "Medium",
                "notes": "Sweet honey with hay notes"
            },
            {
                "name": "Acid Kuba Kuba",
                "strength": "Mild",
                "notes": "Sweet and aromatic honey notes"
            }
        ],
        "alcohol": [
            {
                "name": "Crown Royal Honey",
                "type": "Bourbon",
                "notes": "Honey-infused bourbon's natural sweetness resonates with honey chocolate's golden character. The whiskey's smoothness prevents overpowering while spice notes add intrigue. The pairing feels effortless—like honey was meant to meet honey. Serve neat or over ice."
            },
            {
                "name": "Chaucer's Medieval Mead",
                "type": "Mead",
                "notes": "Mead—honey wine—creates the most authentic pairing possible. Both are honey-based, so flavor alignment is inevitable. The mead's fermented character adds depth beyond simple sweetness. The pairing is historical, festive, and indulgent. Serve chilled or at room temperature."
            },
            {
                "name": "Mount Gay Rum",
                "type": "Golden Rum",
                "notes": "This Barbadian gold rum brings vanilla, caramel, and tropical sweetness that complement honey chocolate's warmth. The rum adds richness and complexity while spice notes create balance. The pairing feels warm and approachable. Serve neat or with a splash of water to open flavors."
            }
        ]
    }
}

def get_all_flavors():
    """Get list of all available flavor notes."""
    return sorted([{"id": key, "name": value["name"]} for key, value in FLAVOR_NOTES.items()], 
                   key=lambda x: x["name"])

def get_flavor_recommendation(flavor_id):
    """Get recommendations for a specific flavor note."""
    if flavor_id not in FLAVOR_NOTES:
        return None
    return FLAVOR_NOTES[flavor_id]
