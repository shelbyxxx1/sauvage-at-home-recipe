import os


RECIPE = """Sauvage at Home - inspired-by, not commercial.
30.00 g at 15% w/w. 0.01 g scale, glass sprayer; % of 4.50 g concentrate:
Top: Calabrian bergamot FCF (furanocoumarin-free) oil 1.80 g (40%); bright citrus.
Heart: lavender oil 1.17 g (26%), Sichuan pepper oil 0.36 g (8%), star anise oil 0.09 g (2%); peppered aromatic.
Base: ambroxan (Ambrox Super) 0.90 g (20%), vanilla absolute 0.18 g (4%); lasting warm woody amber.
Alcohol: 25.50 g perfumer's alcohol (96% ethanol), not rubbing alcohol; 4.50+25.50=30.00 g.
1) Dissolve base in 10.00 g alcohol: off-heat water bath <40 C. Add heart, top last; shake. Seal; macerate in dark 7 days; shake daily.
2) Add remaining 15.50 g alcohol; shake, dark 14 days. Test on blotters, not skin, while resting.
Flammable: ventilate; no flames/sparks. Gloves; protect eyes. Patch-test 1 dab on inner elbow, wait 24 h; stop for redness/itch; no broken skin. Keep off sun-exposed skin until dry. Label/date; store upright, cool/dark, away from kids/heat."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(RECIPE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
