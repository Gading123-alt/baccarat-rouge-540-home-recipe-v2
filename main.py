"""Write the Baccarat Rouge 540 inspired home recipe entry.

The formula is an original inspired-by blend built from the public
note list. Everything is weighed in grams on a 0.01 g scale and the
three layers close at exactly 100 percent of the concentrate.
"""

import os
from pathlib import Path

ENTRY = (
    "10.00g concentrate, 0.01g scale, perfumery supplier. "
    "Top 18.5%: safraleine (saffron) 0.35g/3.5%, Hedione (jasmine) 1.50g/15%. "
    "Heart 26.5%: Iso E Super (amberwood) 2.40g/24%, jasmine abs. 0.25g/2.5%. "
    "Base 55%: ambroxan 2.80g/28%, ethyl maltol (sugar caramel) 1.30g/13%, "
    "cedar 0.60g/6%, fir balsam 0.50g/5%, oakmoss 0.10g/1%, "
    "benzyl benzoate 0.20g/2%. Layers close at 100%.\n"
    "Warm Hedione+Iso E to 40C; stir in ambroxan+ethyl maltol till clear; add "
    "cedar/fir/oakmoss/benzyl benzoate/jasmine; safraleine last, so it "
    "can't bulldoze it. Dilute 2.00g concentrate + 8.00g 190-proof perfumer's "
    "ethanol (20% extrait). Seal dark; shake daily 7 days; macerate 21 days; "
    "rest 48h.\n"
    "Wear 2 sprays chest/neck, don't rub wrists: 0-15min metallic saffron-jasmine, "
    "1h amberwood, 6-10h ambroxan-caramel skin scent. Too medicinal: ethyl maltol "
    "13->10%, Hedione +3%. Saffron harsh: safraleine 3.5->2.5%. Crystals: warm 40C, "
    "shake, never add water. Patch-test (oakmoss 0.2% finished); flammable; store cool/dark."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
