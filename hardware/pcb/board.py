"""Pet bowl scale board. It hangs in the back of the base with its parts facing the floor, so that the
XIAO's light shines through the thin window. x is the base's x, and y is the base's y with the sign turned."""
import os, pathlib, sys
import boardkit
from boardkit import Board, run

b = Board("pet_bowl", "Pet bowl scale board",
          outline=[(-39, -90), (39, -90), (39, -70.6), (20.4, -70.6, .5), (20.4, -63.0), (-20.4, -63.0), (-20.4, -70.6, .5), (-39, -70.6)],
          radius=1.0, holes=[(-36.6, -73.0, 2.2), (36.6, -73.0, 2.2), (21.5, -87.6, 2.2)],
          texts=[(t, -33.0 + 2.5 * i, -83.15, {"size": 0.8}) for i, t in enumerate(("E+", "E-", "A-", "A+"))],
          notes=["Pins as in pet_bowl.ino: D0 push button to GND, D6 HX711 DOUT, D7 HX711 PD_SCK (HIGH = asleep).",
                 "The HX711 makes 1.25 V x (15k + 10k) / 10k = 3.1 V for the load cell, and switches it off while asleep.",
                 "Compare the HX711 circuit with the maker's data sheet before ordering."])
b.core(xiao=(-9.3, -75.4), wio=(9.3, -75.4), rot=0, d0="BUTTON", d6="SCALE_DATA", d7="SCALE_CLOCK")
b.battery(plug=(29.5, -77.0), fet=(22.8, -78.4), res=(22.8, -74.4))
b.radio_caps(c10u=(6.2, -75.0), c100n=(11.6, -75.0))
B = "Push button on the underside"
b.jst("J3", "XH", 2, "BUTTON", {1: "BUTTON", 2: "GND"}, (29.0, -85.6), 0, None, B)
B = "Load cell amplifier"
b.jst("J2", "XH", 4, "LOAD CELL", {1: "LOAD_PWR", 2: "GND", 3: "CELL_N", 4: "CELL_P"}, (-33.0, -86.4), 0, None, B)
b.add("U3", "Analog_ADC:HX711", "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm", "HX711", {1: "+3V3", 2: "AMP_BASE", 3: "LOAD_PWR", 4: "AMP_FB", 5: "GND", 6: "AMP_REF", 7: "IN_N", 8: "IN_P",
      9: "GND", 10: "GND", 11: "SCALE_CLOCK", 12: "SCALE_DATA", 13: None, 14: "GND", 15: "GND", 16: "+3V3"}, (-28.5, -74.7), 90, "HX711", "24-bit converter for load cells, SOP-16", B)
b.add("Q2", "Transistor_BJT:SS8550", "Package_TO_SOT_SMD:SOT-23", "SS8550", {1: "AMP_BASE", 2: "+3V3", 3: "LOAD_PWR"}, (-36.7, -77.8), 90, "SS8550", "PNP transistor, SOT-23, pins 1 B, 2 E, 3 C", B)
b.res("R2", "15k", {1: "LOAD_PWR", 2: "AMP_FB"}, (-33.0, -79.45), 0, block=B)
b.res("R3", "10k", {1: "AMP_FB", 2: "GND"}, (-29.4, -79.45), 0, block=B)
b.cap("C5", "100nF", {1: "GND", 2: "AMP_REF"}, (-25.8, -79.45), 0, block=B)
b.cap("C6", "100nF", {1: "IN_N", 2: "IN_P"}, (-22.2, -79.45), 0, block=B)
b.cap("C3", "10uF", {1: "LOAD_PWR", 2: "GND"}, (-36.6, -81.45), 0, kind="X5R 10 V", block=B)
b.cap("C4", "100nF", {1: "LOAD_PWR", 2: "GND"}, (-33.0, -81.45), 0, block=B)
b.res("R4", "100", {1: "CELL_N", 2: "IN_N"}, (-27.0, -81.45), 0, block=B)
b.res("R5", "100", {1: "CELL_P", 2: "IN_P"}, (-23.3, -81.45), 0, block=B)
b.cap("C7", "100nF", {1: "+3V3", 2: "GND"}, (-21.0, -74.2), 90, block=B)
run(b)

if sys.argv[1] == "schematic":
    # The load cell's supply comes out of a transistor, which KiCad's check does not take for a supply.
    # A flag beside the ground's flag says that it is one.
    import re
    f = pathlib.Path(os.environ["BOARD_DIR"]) / "pet_bowl.kicad_sch"; t = f.read_text()
    i = t.index('(property "Reference" "#FLG01"'); i = t.rindex("(symbol (lib_id", 0, i)
    j = t.index("\n(symbol (lib_id", i + 5) if "\n(symbol (lib_id" in t[i + 5:] else t.index("\n(wire", i)
    j = min(j, t.index("\n(wire", i)); flag = t[i:j]
    x, y = map(float, re.search(r"\(at ([\d.]+) ([\d.]+) 0\) \(unit", flag).groups()); nx, ny = x, y + 20.32
    new = flag.replace("#FLG01", "#FLG02").replace(f"(at {x:.2f} {y:.2f}", f"(at {nx:.2f} {ny:.2f}")
    new = re.sub(r'\(uuid "[^"]*"\)', f'(uuid "{boardkit.uid("pet_bowl#FLG02")}")', new, count=1)
    new += f'\n(label "LOAD_PWR" (at {nx:.2f} {ny:.2f} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{boardkit.uid("pet_bowlflag2")}"))'
    f.write_text(t[:j] + "\n" + new + t[j:])
