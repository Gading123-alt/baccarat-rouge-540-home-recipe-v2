import os

ENTRY = (
    "BR540-inspired extrait, original home blend from public notes. "
    "Concentrate 10.00g=100%, weighed on a 0.01g scale: "
    "ambroxan 3.00g (30%), Hedione 2.00g (20%), Iso E Super 1.80g (18%), ethyl "
    "maltol 0.90g (9%), Atlas cedarwood 0.70g (7%), Safraleine 0.60g (6%), fir "
    "balsam absolute 0.40g (4%), jasmine sambac absolute 0.30g (3%), coumarin 0.20g "
    "(2%), oakmoss absolute 0.10g (1%). In a 40C water bath dissolve ethyl maltol "
    "and ambroxan first, cedar, fir, oakmoss next, Hedione and Iso E Super after, "
    "Safraleine and jasmine last for a bright saffron-jasmine top. Dilute 2.00g "
    "concentrate into 8.00g perfumer's alcohol for a 20% extrait. Macerate 21 days "
    "dark, 18-22C, shaking daily week one. Wear 2 sprays on chest; never rub wrists. "
    "Fixes: too sweet, cut ethyl maltol to 0.70g and add 0.20g Iso E Super; flat "
    "after 2 hours, raise ambroxan to 3.20g; harsh top, macerate 7 more days. "
    "Patch-test first (oakmoss held at 1%). Saffron sparkle, amber-sugar heart, "
    "balsam-cedar drydown, 8-10 hours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
