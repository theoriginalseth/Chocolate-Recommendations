import {useMemo, useState} from "react";
import "./App.css";

const pairingData = {
  Almond: {
    description: "Nutty, smooth, and slightly buttery with a soft roasted finish.",
    cigars: [
      {name: "Arturo Fuente Hemingway Short Story", strength: "Medium", notes: "Cedar, toasted nuts, and creamy spice"},
      {name: "Oliva Serie V Melanio", strength: "Medium-Full", notes: "Rich body with almond and cocoa undertones"},
      {name: "Davidoff Grand Cru No. 2", strength: "Mild-Medium", notes: "Elegant draw with nutty and woody character"}
    ],
    spirits: [
      {name: "Amaretto", type: "Liqueur", notes: "A direct almond echo that enhances sweetness"},
      {name: "Woodford Reserve", type: "Bourbon", notes: "Vanilla and oak balance roasted almond notes"},
      {name: "Frangelico", type: "Hazelnut Liqueur", notes: "Nut-forward and dessert-like pairing"}
    ]
  },
  Caramel: {
    description: "Rich, buttery sweetness with a mellow toasted sugar finish.",
    cigars: [
      {name: "Macanudo Café", strength: "Mild", notes: "Creamy body with sweet wood and light toast"},
      {name: "Romeo y Julieta Reserva Real", strength: "Mild-Medium", notes: "Soft spice and buttery smoothness"},
      {name: "Perdomo Champagne 10th Anniversary", strength: "Medium", notes: "Cream, cedar, and caramelized sweetness"}
    ],
    spirits: [
      {name: "Maker's Mark", type: "Bourbon", notes: "Caramel, vanilla, and a warm finish"},
      {name: "Baileys Irish Cream", type: "Cream Liqueur", notes: "Dessert-style match with silky sweetness"},
      {name: "Diplomático Reserva Exclusiva", type: "Rum", notes: "Toffee-heavy and smooth"}
    ]
  },
  Cashew: {
    description: "Creamy, mellow, and lightly sweet with soft roasted depth.",
    cigars: [
      {name: "Ashton Classic", strength: "Mild", notes: "Smooth, creamy smoke with light nuttiness"},
      {name: "Alec Bradley Connecticut", strength: "Mild-Medium", notes: "Balanced and easy with toasted notes"},
      {name: "Montecristo White Series", strength: "Mild-Medium", notes: "Cream, cedar, and nutty finish"}
    ],
    spirits: [
      {name: "Jameson", type: "Irish Whiskey", notes: "Clean, soft, and not too aggressive"},
      {name: "Disaronno", type: "Liqueur", notes: "Nut-forward sweetness complements cashew"},
      {name: "Flor de Caña 12", type: "Rum", notes: "Dry sweetness with gentle vanilla"}
    ]
  },
  Cherry: {
    description: "Bright fruit sweetness with a slightly tart, juicy finish.",
    cigars: [
      {name: "Tabak Especial Dulce", strength: "Mild", notes: "Sweet aromatic body that plays well with fruit"},
      {name: "Deadwood Sweet Jane", strength: "Medium", notes: "Bold sweetness and dark fruit vibe"},
      {name: "ACID Kuba Kuba", strength: "Mild", notes: "Aromatic profile with sweet herbal cherry-adjacent notes"}
    ],
    spirits: [
      {name: "Old Forester 1910", type: "Bourbon", notes: "Dark cherry, oak, and caramel depth"},
      {name: "Luxardo Sangue Morlacco", type: "Cherry Liqueur", notes: "A full-on cherry bomb in the best way"},
      {name: "Port Wine", type: "Fortified Wine", notes: "Berry-rich and smooth"}
    ]
  },
  Espresso: {
    description: "Dark roast bitterness with bold depth and lingering intensity.",
    cigars: [
      {name: "Liga Privada No. 9", strength: "Full", notes: "Dense, dark, and packed with espresso-like richness"},
      {name: "My Father Le Bijou 1922", strength: "Full", notes: "Pepper, cocoa, and roast-heavy profile"},
      {name: "Padrón 1964 Anniversary", strength: "Medium-Full", notes: "Chocolate, coffee, and earth"}
    ],
    spirits: [
      {name: "Espresso Martini", type: "Cocktail", notes: "Obvious move, still elite"},
      {name: "Buffalo Trace", type: "Bourbon", notes: "Vanilla smooths out the roast bitterness"},
      {name: "Kahlúa", type: "Coffee Liqueur", notes: "Leans fully into the espresso profile"}
    ]
  },
  Granola: {
    description: "Toasty, oaty, slightly honeyed, and comfortably earthy.",
    cigars: [
      {name: "Brick House Connecticut", strength: "Mild-Medium", notes: "Toasted grain and cream notes"},
      {name: "Charter Oak Connecticut", strength: "Mild-Medium", notes: "Easygoing with soft nuttiness"},
      {name: "E.P. Carrillo New Wave", strength: "Medium", notes: "Balanced spice and warm toast"}
    ],
    spirits: [
      {name: "Bulleit Bourbon", type: "Bourbon", notes: "Spice and grain play well with oat notes"},
      {name: "Chaucer's Mead", type: "Mead", notes: "Honeyed pairing that fits naturally"},
      {name: "Mount Gay Eclipse", type: "Rum", notes: "Warm and slightly sweet"}
    ]
  },
  Hazelnut: {
    description: "Deep roasted nuttiness with sweet, creamy richness.",
    cigars: [
      {name: "Nub Connecticut", strength: "Mild-Medium", notes: "Creamy smoke with nut and toast notes"},
      {name: "Avo Uvezian", strength: "Medium", notes: "Smooth and elegant with sweet nuttiness"},
      {name: "CAO Brazilia", strength: "Medium-Full", notes: "Dark sweetness and earthy depth"}
    ],
    spirits: [
      {name: "Frangelico", type: "Hazelnut Liqueur", notes: "Basically built for this"},
      {name: "Elijah Craig Small Batch", type: "Bourbon", notes: "Caramel and oak support roasted hazelnut"},
      {name: "Hennessy VS", type: "Cognac", notes: "Round fruit and warmth for a richer finish"}
    ]
  },
  Honey: {
    description: "Smooth and sweet with warm spice.",
    cigars: [
      {name: "Avo Uvezian", strength: "Medium", notes: "Smooth with honey sweetness"},
      {name: "CAO Brazilia", strength: "Medium", notes: "Sweet honey with hay notes"},
      {name: "ACID Kuba Kuba", strength: "Mild", notes: "Sweet and aromatic honey notes"}
    ],
    spirits: [
      {name: "Crown Royal Honey", type: "Whiskey", notes: "Sweet and smooth"},
      {name: "Chaucer's Medieval Mead", type: "Mead", notes: "Honey-based perfect pairing"},
      {name: "Mount Gay Rum", type: "Golden Rum", notes: "Sweet and warm"}
    ]
  },
  Mint: {
    description: "Cool, crisp, and refreshing with clean herbal lift.",
    cigars: [
      {name: "Davidoff Signature 2000", strength: "Mild", notes: "Clean profile that doesn't fight the mint"},
      {name: "Montecristo White", strength: "Mild-Medium", notes: "Creamy body with restrained spice"},
      {name: "Ashton Cabinet", strength: "Mild-Medium", notes: "Silky and refined"}
    ],
    spirits: [
      {name: "Irish Coffee", type: "Cocktail", notes: "Warmth balances cool mint freshness"},
      {name: "Crème de Menthe", type: "Liqueur", notes: "Lean into the mint, chaos but controlled"},
      {name: "Glenmorangie Original", type: "Scotch", notes: "Light citrus and vanilla soften the herbal edge"}
    ]
  },
  Orange: {
    description: "Citrusy brightness with sweet zest and lively warmth.",
    cigars: [
      {name: "Arturo Fuente Chateau Fuente", strength: "Mild-Medium", notes: "Cedar and subtle spice with orange-friendly softness"},
      {name: "E.P. Carrillo Encore", strength: "Medium", notes: "Rich body with citrus-compatible spice"},
      {name: "H. Upmann Connecticut", strength: "Mild", notes: "Smooth and crisp enough for bright pairings"}
    ],
    spirits: [
      {name: "Grand Marnier", type: "Orange Liqueur", notes: "Classic orange-and-caramel pairing"},
      {name: "Old Fashioned", type: "Cocktail", notes: "Orange peel and bourbon are a strong match"},
      {name: "Cointreau", type: "Triple Sec", notes: "Clean citrus lift with sweet edge"}
    ]
  },
  Peppermint: {
    description: "Sharper and cooler than mint, with a stronger refreshing bite.",
    cigars: [
      {name: "Macanudo Inspirado White", strength: "Mild-Medium", notes: "Light spice that stays out of the way"},
      {name: "Ashton Classic", strength: "Mild", notes: "Creamy and subtle enough for peppermint"},
      {name: "Davidoff Aniversario Special R", strength: "Medium", notes: "Elegant, refined, and balanced"}
    ],
    spirits: [
      {name: "Peppermint Schnapps", type: "Liqueur", notes: "Strong mint intensity for bold fans"},
      {name: "Baileys Mint", type: "Cream Liqueur", notes: "Dessert-like and smooth"},
      {name: "White Russian", type: "Cocktail", notes: "Creamy richness offsets peppermint sharpness"}
    ]
  },
  Vanilla: {
    description: "Soft, creamy sweetness with warm dessert-like comfort.",
    cigars: [
      {name: "Macanudo Gold Label", strength: "Mild", notes: "Creamy and smooth with soft sweetness"},
      {name: "Perdomo Connecticut", strength: "Mild-Medium", notes: "Vanilla-friendly cedar and cream"},
      {name: "Ashton Classic Magnum", strength: "Mild", notes: "Refined and mellow"}
    ],
    spirits: [
      {name: "Vanilla Crown Royal", type: "Whiskey", notes: "Sweet vanilla-on-vanilla pairing"},
      {name: "Bourbon Cream", type: "Cream Liqueur", notes: "Dessert smoothness with a warm finish"},
      {name: "Diplomático Mantuano", type: "Rum", notes: "Vanilla and spice with gentle richness"}
    ]
  }
};

const strengthClassMap = {
  Mild: "mild",
  "Mild-Medium": "mild-medium",
  Medium: "medium",
  "Medium-Full": "medium-full",
  Full: "full",
  Bourbon: "spirit",
  Whiskey: "spirit",
  Rum: "spirit",
  Mead: "spirit",
  Liqueur: "spirit",
  Cocktail: "spirit",
  Cognac: "spirit",
  "Golden Rum": "spirit",
  "Irish Whiskey": "spirit",
  Scotch: "spirit",
  "Cream Liqueur": "spirit",
  "Orange Liqueur": "spirit",
  "Coffee Liqueur": "spirit",
  "Hazelnut Liqueur": "spirit",
  "Fortified Wine": "spirit",
  "Triple Sec": "spirit",
  "Cherry Liqueur": "spirit",
};

const flavorNames = Object.keys(pairingData);

function PairingCard({item, category}) {
  const typeOrStrength = item.strength || item.type;
  const badgeClass = strengthClassMap[typeOrStrength] || "default";

  return (
    <article className="pairing-card">
      <div className="card-row">
        <span className="card-badge">{category}</span>
        <span className={`strength-badge ${badgeClass}`}>{typeOrStrength}</span>
      </div>

      <h4>{item.name}</h4>
      <p className="card-label">Tasting Notes</p>
      <p className="card-notes">{item.notes}</p>
    </article>
  );
}

export default function App() {
  const [selectedFlavor, setSelectedFlavor] = useState("Honey");

  const selected = useMemo(() => pairingData[selectedFlavor], [selectedFlavor]);

  const handleReset = () => {
    setSelectedFlavor("Honey");
    window.scrollTo({top: 0, behavior: "smooth"});
  };

  return (
    <div className="page-bg">
      <div className="glow glow-1"></div>
      <div className="glow glow-2"></div>
      <div className="glow glow-3"></div>

      <main className="app-shell">
        <section className="app-panel">
          <header className="hero">
            <div className="hero-pattern"></div>

            <div className="hero-content">
              <p className="eyebrow">Luxury Pairing Experience</p>
              <h1>Cigar & Chocolate Companion</h1>
              <p className="hero-subtitle">
                Discover refined cigar and spirit pairings tailored to each chocolate flavor.
              </p>
            </div>
          </header>

          <div className="content">
            <section className="section">
              <div className="section-header">
                <div>
                  <p className="section-kicker">Flavor Selection</p>
                  <h2>Choose a Chocolate Flavor</h2>
                </div>

                <p className="section-copy">
                  Select a flavor to instantly update the pairing recommendations below.
                </p>
              </div>

              <div className="flavor-grid">
                {flavorNames.map((flavor) => (
                  <button
                    key={flavor}
                    className={`flavor-chip ${flavor === selectedFlavor ? "active" : ""}`}
                    type="button"
                    onClick={() => setSelectedFlavor(flavor)}
                    aria-pressed={flavor === selectedFlavor}
                  >
                    {flavor}
                  </button>
                ))}
              </div>
            </section>

            <section className="section">
              <div className="spotlight-card">
                <div className="spotlight-copy">
                  <p className="section-kicker">Selected Flavor</p>
                  <h3>{selectedFlavor}</h3>
                  <p>{selected.description}</p>
                </div>

                <div className="spotlight-side">
                  <span className="spotlight-chip">Curated Luxury Match</span>
                </div>
              </div>
            </section>

            <section className="section">
              <div className="subsection-header">
                <h3>Cigar Pairings</h3>
                <p>Chosen to complement the flavor profile without overpowering it.</p>
              </div>

              <div className="card-grid">
                {selected.cigars.map((item) => (
                  <PairingCard key={item.name} item={item} category="Cigar" />
                ))}
              </div>
            </section>

            <section className="section">
              <div className="subsection-header">
                <h3>Spirit & Alcohol Pairings</h3>
                <p>Balanced pairings for sweetness, warmth, spice, and finish.</p>
              </div>

              <div className="card-grid">
                {selected.spirits.map((item) => (
                  <PairingCard key={item.name} item={item} category="Spirit" />
                ))}
              </div>
            </section>

            <section className="section action-row">
              <button className="secondary-button" type="button" onClick={handleReset}>
                Reset to Honey
              </button>
            </section>
          </div>

          <footer className="footer">
            Enjoy responsibly. Recommended for adults 21+.
          </footer>
        </section>
      </main>
    </div>
  );
}
