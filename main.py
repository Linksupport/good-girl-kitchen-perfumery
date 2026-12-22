from pathlib import Path

TEXT = """Inspired by Good Girl, not the original.
Top: almond, coffee. Heart: tuberose, jasmine sambac. Base: tonka bean, cacao, vanilla.
30 g batch, 20% fragrance load.

Perfumer's alcohol: 24.0 g
Almond absolute: 1.0 g
Coffee absolute: 0.8 g
Tuberose absolute: 0.8 g
Jasmine sambac absolute: 0.8 g
Tonka bean absolute: 1.0 g
Cacao absolute: 0.8 g
Vanilla absolute: 0.8 g
Total: 30.0 g (fragrance: 6.0 g)

Mix
1. Work on a clean bench, away from flames, with gloves on.
2. Pour the alcohol into a glass beaker.
3. Add each absolute one at a time, stirring gently until dissolved.
4. Transfer to a labelled glass spray bottle.

Maceration: 2 weeks in a cool dark place, shaking daily.
Curing: 4 weeks before first wear.
Patch test: dab on inner forearm; wait 24 hours. Stop if itchy or red.
External use only. Do not ingest. Flammable; keep from children."""

INGREDIENTS_G = {
    "Perfumer's alcohol": 24.0,
    "Almond absolute": 1.0,
    "Coffee absolute": 0.8,
    "Tuberose absolute": 0.8,
    "Jasmine sambac absolute": 0.8,
    "Tonka bean absolute": 1.0,
    "Cacao absolute": 0.8,
    "Vanilla absolute": 0.8,
}


def write_entry(text: str):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    return None


def main():
    assert len(TEXT) <= 1000, f"over limit: {len(TEXT)}"
    total = round(sum(INGREDIENTS_G.values()), 6)
    fragrance = round(total - INGREDIENTS_G["Perfumer's alcohol"], 6)
    assert abs(total - 30.0) < 1e-9, total
    assert abs(fragrance - 6.0) < 1e-9, fragrance
    assert abs(fragrance / total * 100 - 20.0) < 1e-9
    written = write_entry(TEXT)
    print(TEXT)
    print(f"\n[chars: {len(TEXT)}] [ingredient sum: {total} g] "
          f"[fragrance: {fragrance} g = {fragrance / total * 100:.1f}%] "
          f"[written: {written}]")


if __name__ == "__main__":
    main()
