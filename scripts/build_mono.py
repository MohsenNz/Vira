"""Build the desktop Vira Mono font from the bundled Vira TrueType font."""

from pathlib import Path

from fontTools.misc.roundTools import otRound
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, flagOverlapSimple
from fontTools.ttLib.tables.ttProgram import Program


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "vira.ttf"
OUTPUT = ROOT / "src" / "ViraMono-Regular.ttf"
PERSIAN_WIDTH = 750


def widen_outlines(font, persian_glyphs, scale):
    outlines = font["glyf"]
    widened = {}
    for name in persian_glyphs:
        original = outlines[name]
        coordinates, endpoints, flags = original.getCoordinates(outlines)
        glyph = Glyph()
        glyph.numberOfContours = len(endpoints)
        if endpoints:
            # Decompose composites before scaling so component offsets scale too.
            glyph.coordinates = coordinates.copy()
            glyph.coordinates.scale((scale, 1))
            glyph.coordinates.toInt()
            glyph.endPtsOfContours = list(endpoints)
            glyph.flags = flags[:]
            if original.isComposite():
                glyph.flags[0] |= flagOverlapSimple
            # The original TrueType hints refer to the unscaled outlines.
            glyph.program = Program()
            glyph.program.fromBytecode([])
        widened[name] = glyph

    for name, glyph in widened.items():
        outlines[name] = glyph


def scale_mark_anchors(font, persian_glyphs, scale):
    for lookup in font["GPOS"].table.LookupList.Lookup:
        if lookup.LookupType != 4:
            continue
        for subtable in lookup.SubTable:
            for name, record in zip(
                subtable.MarkCoverage.glyphs, subtable.MarkArray.MarkRecord
            ):
                if name in persian_glyphs:
                    anchor = record.MarkAnchor
                    anchor.XCoordinate = otRound(anchor.XCoordinate * scale)
            for name, record in zip(
                subtable.BaseCoverage.glyphs, subtable.BaseArray.BaseRecord
            ):
                if name in persian_glyphs:
                    for anchor in record.BaseAnchor:
                        if anchor is not None:
                            anchor.XCoordinate = otRound(anchor.XCoordinate * scale)


def rename_font(font):
    names = {
        1: "Vira Mono",
        3: "ViraMono-Regular; Version 1.000",
        4: "Vira Mono Regular",
        5: "Version 1.000",
        6: "ViraMono-Regular",
    }
    for record in font["name"].names:
        if record.nameID in names:
            record.string = names[record.nameID]
    font["head"].fontRevision = 1.0
    font["post"].isFixedPitch = 1
    font["OS/2"].panose.bFamilyType = 2
    font["OS/2"].panose.bProportion = 9


def main():
    with TTFont(SOURCE, recalcTimestamp=False) as font:
        metrics = font["hmtx"].metrics
        cmap = font.getBestCmap()
        cell_width, _ = metrics[cmap[ord(" ")]]
        persian_glyphs = {
            name for name, (width, _) in metrics.items() if width == PERSIAN_WIDTH
        }
        scale = cell_width / PERSIAN_WIDTH
        widen_outlines(font, persian_glyphs, scale)
        scale_mark_anchors(font, persian_glyphs, scale)

        marks = font["GDEF"].table.GlyphClassDef.classDefs
        for name in persian_glyphs:
            _, bearing = metrics[name]
            width = 0 if marks.get(name) == 3 else cell_width
            metrics[name] = width, otRound(bearing * scale)

        for name in ("nonmarkingreturn", cmap[0x202F]):
            _, bearing = metrics[name]
            metrics[name] = cell_width, bearing

        rename_font(font)
        font["OS/2"].recalcAvgCharWidth(font)
        font.save(OUTPUT)


if __name__ == "__main__":
    main()
