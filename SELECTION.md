# Recipe selection

Four original drafts, written in this session after kit initialization. Counts
include internal line breaks but exclude the single output terminator. All are
ASCII. These are local, qualitative rubric decisions, not live judge results or
claims of a laboratory-tested match to the commercial perfume.

| Draft | Structure | Recipe characters | File characters |
| --- | --- | ---: | ---: |
| A | 15% w/w, balanced, 7-day preblend + 14-day diluted rest | 964 | 965 |
| B | 12% w/w, pepper-forward, same staged rest | 952 | 953 |
| C | 18% w/w, citrus/anise-forward, same staged rest | 947 | 948 |
| D | 15% w/w, A's balance, no preblend rest + 14-day diluted rest | 974 | 975 |

## Complete candidates

### A: balanced, staged

```text
Sauvage at Home - inspired-by, not commercial.
30.00 g at 15% w/w. Use a 0.01 g scale, glass sprayer. g (% of 4.50 g concentrate):
Top: Calabrian bergamot FCF (furanocoumarin-free) oil 1.80 g (40%); bright citrus.
Heart: lavender oil 1.17 g (26%), Sichuan pepper oil 0.36 g (8%), star anise oil 0.09 g (2%); peppered aromatic.
Base: ambroxan (Ambrox Super) 0.90 g (20%), vanilla absolute 0.18 g (4%); lasting woody amber.
Alcohol: 25.50 g perfumer ethanol 96%, not rubbing alcohol; 4.50+25.50=30.00 g.
1) Dissolve base in 10.00 g alcohol: off-heat water bath <40 C. Add heart, top last; shake. Seal, dark 7 days; shake daily.
2) Add remaining 15.50 g alcohol; shake, dark 14 days. Test on blotters, not skin, while resting.
Flammable: ventilate; no flames/sparks. Gloves; protect eyes. Patch-test 1 dab on inner elbow, wait 24 h; stop for redness/itch; no broken skin. Keep off sun-exposed skin until dry. Label/date; store upright, cool/dark, away from kids/heat.
```

### B: Clear Pepper

```text
Clear Pepper - Sauvage inspired-by, not commercial.
30.00 g at 12% w/w. Use a 0.01 g scale, glass sprayer. g (% of 3.60 g concentrate):
Top: Calabrian bergamot FCF oil 1.44 g (40%); bright citrus.
Heart: lavender oil 0.90 g (25%), Sichuan pepper oil 0.36 g (10%), star anise oil 0.09 g (2.5%); peppered aromatic.
Base: ambroxan (Ambrox Super) 0.72 g (20%), vanilla absolute 0.09 g (2.5%); lasting woody amber.
Alcohol: 26.40 g perfumer ethanol 96%, not rubbing alcohol; 3.60+26.40=30.00 g.
1) Dissolve base in 10.00 g alcohol: off-heat water bath <40 C. Add heart, top last; shake. Seal, dark 7 days; shake daily.
2) Add remaining 16.40 g alcohol; shake, dark 14 days. Test on blotters, not skin, while resting.
Flammable: ventilate; no flames/sparks. Gloves; protect eyes. Patch-test 1 dab on inner elbow, wait 24 h; stop for redness/itch; no broken skin. Keep off sun-exposed skin until dry. Label/date; store upright, cool/dark, away from kids/heat.
```

### C: Brisk Amber

```text
Brisk Amber - Sauvage inspired-by, not commercial.
30.00 g at 18% w/w. Use a 0.01 g scale, glass sprayer. g (% of 5.40 g concentrate):
Top: Calabrian bergamot FCF oil 2.70 g (50%); bright citrus.
Heart: lavender oil 1.08 g (20%), Sichuan pepper oil 0.54 g (10%), star anise oil 0.27 g (5%); peppered aromatic.
Base: ambroxan (Ambrox Super) 0.54 g (10%), vanilla absolute 0.27 g (5%); lasting woody amber.
Alcohol: 24.60 g perfumer ethanol 96%, not rubbing alcohol; 5.40+24.60=30.00 g.
1) Dissolve base in 10.00 g alcohol: off-heat water bath <40 C. Add heart, top last; shake. Seal, dark 7 days; shake daily.
2) Add remaining 14.60 g alcohol; shake, dark 14 days. Test on blotters, not skin, while resting.
Flammable: ventilate; no flames/sparks. Gloves; protect eyes. Patch-test 1 dab on inner elbow, wait 24 h; stop for redness/itch; no broken skin. Keep off sun-exposed skin until dry. Label/date; store upright, cool/dark, away from kids/heat.
```

### D: balanced, immediate dilution

```text
Sauvage at Home - inspired-by, not commercial.
30.00 g at 15% w/w. Use a 0.01 g scale, glass sprayer. g (% of 4.50 g concentrate):
Top: Calabrian bergamot FCF (furanocoumarin-free) oil 1.80 g (40%); bright citrus.
Heart: lavender oil 1.17 g (26%), Sichuan pepper oil 0.36 g (8%), star anise oil 0.09 g (2%); peppered aromatic.
Base: ambroxan (Ambrox Super) 0.90 g (20%), vanilla absolute 0.18 g (4%); lasting woody amber.
Alcohol: 25.50 g perfumer ethanol 96%, not rubbing alcohol; 4.50+25.50=30.00 g.
1) Dissolve base in 10.00 g alcohol: off-heat water bath <40 C. Add heart, top last; shake. No separate concentrate rest.
2) Add remaining 15.50 g alcohol; seal, dark 14 days; shake daily. Test on blotters, not skin, while resting.
Flammable: ventilate; no flames/sparks. Gloves; protect eyes. Patch-test 1 dab on inner elbow, wait 24 h; stop for redness/itch; no broken skin. Keep off sun-exposed skin until dry. Label/date; store upright, cool/dark, away from kids/heat.
```

## Exact arithmetic

Python's standard-library Decimal verifies every mass/percentage pair, all six
percentages summing to 100%, the aromatic subtotal, the 30.00 g batch, the stated
w/w strength, and the two alcohol portions. Order: bergamot, lavender, pepper,
anise, ambroxan, vanilla.

- A/D: 1.80+1.17+0.36+0.09+0.90+0.18 = 4.50 g;
  40+26+8+2+20+4 = 100%; 4.50+25.50 = 30.00 g; 4.50/30.00 = 15%;
  alcohol 10.00+15.50 = 25.50 g.
- B: 1.44+0.90+0.36+0.09+0.72+0.09 = 3.60 g;
  40+25+10+2.5+20+2.5 = 100%; 3.60+26.40 = 30.00 g; 3.60/30.00 = 12%;
  alcohol 10.00+16.40 = 26.40 g.
- C: 2.70+1.08+0.54+0.27+0.54+0.27 = 5.40 g;
  50+20+10+5+10+5 = 100%; 5.40+24.60 = 30.00 g; 5.40/30.00 = 18%;
  alcohol 10.00+14.60 = 24.60 g.

The initial 10.00 g solvent portion helps dissolve the solid ambroxan and thick
absolute without directly heating flammable alcohol. The seven-day preblend
already contains that solvent; it is not described as a neat concentrate. Final
concentration counts only the six fragrance materials, not the 96% ethanol's
water content, and is by mass, not volume.

## Pairwise tournament, in match order

Every match uses the published criteria in order. All four pass criterion 1:
the same six public notes occupy their required layers, with no added notes.
No later criterion differs enough to overturn the first meaningful difference.

1. B vs C -> B, margin 3. Criterion 2: C's 50% bergamot, 5% potent anise and
   only 10% ambroxan tilt toward citrus/licorice and away from a persistent
   woody-amber foundation. B retains 20% ambroxan and less anise.
2. D vs C -> D, margin 3. Criterion 2: D's 40/26/8/2/20/4 split makes lavender
   clearly second, pepper distinct and anise an accent, with twice C's base
   ambroxan share. C's longer staged rest does not compensate for that drift.
3. D vs B -> D, margin 1. Criterion 2: D slightly favors lavender and vanilla
   softness over B's sharper 10% pepper and 2.5% anise. Both remain plausible;
   this is a modest balance preference, not a claim that 12% is invalid.
4. A vs B -> A, margin 1. Criterion 2: A has D's better-balanced aromatic
   heart and restrained anise; both already have measurable ingredients and
   explicit staged rests, so those later criteria do not reverse the choice.
5. A vs C -> A, margin 3. Criterion 2: A supports a fresh opening with a
   peppered lavender heart and substantial ambroxan, rather than C's more
   anise-heavy heart and weakened woody-amber share. Measurement/process tie.
6. A vs D -> A, margin 1. Criteria 1-3 tie: identical ingredients, layer
   descriptions, masses and percentages. Criterion 4 breaks the tie: A gives
   the preblend 7 days before dilution and the diluted perfume 14 more days;
   D explicitly skips that stage. Safety is equal and does not reverse it.
7. D vs A, reversed-label rematch -> A, margin 1. The same criterion-4
   distinction remains: explicit preblend maturation and subsequent dilution
   give the beginner a fuller staged process. Label order changes nothing.

A wins four consecutive matches, including the runner-up rematch. Final order:
A (champion), D (runner-up), B, C. A's wording is revised after its first actual
run; the winning proportions, solvent split and timing remain unchanged.

## Final wording revision

After running the first 964-character implementation successfully, the real
revision names "perfumer's alcohol (96% ethanol)" explicitly, calls the initial
rest maceration, describes the warm base, and removes redundant header text.
The final recipe in main.py is 983 ASCII characters, or 984 bytes with exactly
one trailing newline. All six masses, percentages, alcohol portions and rest
times are unchanged; the same rubric verdicts therefore hold.

Local validation also exposed the shell's restrictive 0007 umask. The writer
uses 0022 for newly created directories and explicitly sets entry.txt to 0644,
including when an existing file began with restrictive permissions. It never
deletes, replaces, or changes the permissions of an existing output directory.
