import os

RECIPE_LINES = [
    "BR540-inspired extrait, 10.00g concentrate (0.01g scale, g/%): ambroxan 3.00/30, amberwood 1.70/17, ethyl maltol 1.30/13, Hedione 1.00/10, cedarwood 1.00/10, fir balsam abs. 0.60/6, ambrettolide 0.60/6, Safraleine 0.45/4.5, jasmine abs. 0.30/3, atranol-free oakmoss abs. 0.05/0.5 =100%.",
    "Safraleine=saffron, ethyl maltol=sugar cane, ambrettolide=ambergris. Aroma chemicals/absolutes only, not fragrance oils.",
    "Stir ambroxan/ethyl maltol into 40.00g perfumer's alcohol (20% extrait), sealed jar, 35-40C water, till clear. Add absolutes, then amberwood/Hedione/cedar/ambrettolide, Safraleine last. Macerate dark/capped 21 days, shake daily week 1; blotter 7/14/21, ready when saffron calms, amber holds 8h+.",
    "Fixes: crystals=rewarm/shake, no water. Too candy: ethyl maltol -0.30g, Hedione +0.30. Medicinal: Safraleine -0.10, Hedione +0.10. Weak trail: longer maceration or 30g alcohol (25%); more ambroxan blinds you.",
    "2 sprays chest/neck, don't rub; patch-test. Store upright/cool/dark, away from flame.",
]


def main():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(RECIPE_LINES) + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
