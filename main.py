import os
from pathlib import Path

RECIPE = (
    "On a 0.01g scale make 10.00g concentrate: ambroxan 2.80g (28%), "
    "amberwood accord 1.40g (14%), ethyl maltol 1.20g (12%), hedione (jasmine) "
    "1.00g (10%), cedarwood 1.00g (10%), fir balsam 0.80g (8%), "
    "ambergris accord 0.80g (8%), saffron accord 0.60g (6%), oakmoss "
    "0.40g (4%). Warm the ambroxan and ethyl maltol in a little "
    "perfumer's alcohol until clear, add cedar, fir and oakmoss, then "
    "amberwood and ambergris, hedione next, saffron last so its red "
    "edge stays bright. Rest 48h, dilute 4.50g in 25.50g perfumer's "
    "alcohol (15%), macerate 21 days dark, shaking daily; test on a "
    "blotter at days 7, 14 and 21. It opens saffron-jasmine, turns "
    "sweet amberwood by 1h, dries to cedar-fir sugar glass at 6h. Too "
    "sweet? Next batch swap 0.20g ethyl maltol for ambroxan. Too "
    "sharp? Swap 0.20g saffron for hedione. Wear two sprays, store "
    "amber and cool, patch-test first, never wear it neat."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
