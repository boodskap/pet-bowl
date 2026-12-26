# Pet Bowl Scale

Tells you when your pet's bowl needs filling. The bowl stands on a closed, splash-shedding scale that weighs food or water and sends the result by LoRa to a [home receiver](https://github.com/boodskap/lora-receiver) or to a LoRaWAN gateway. The receiver can pass it on to [Boodskap](https://boodskap.io), an IoT platform.

![A pet bowl on the scale, with the steel plate between them](docs/images/in_use.png)

![Top and bottom of the circuit board](docs/images/pcb.png)

![The board with the radio boards on it](docs/images/pcb_assembled.png)

> [!NOTE]
> This is an open-source prototype, shared for you to build, learn from and improve. The programs are tested on a computer, and trying them on real boards is the next step. Please review the design for your own needs and use it at your own discretion. If you build one, we'd love to hear how it goes. Companies are welcome to take it further: see [To make this a product](#to-make-this-a-product).

## What it does

- **What is left** in percent, and the weight.
- **Time to refill:** a warning on the receiver when less than 200 g is left. You choose the amount.
- **A paw is not a meal.** While a pet moves the scale or leans on it, it waits and looks again 2 minutes later.
- **Nothing to chew within reach.** No cable. The battery is in the underside, face down, behind a bar that needs a screwdriver.
- **Food and water touch only steel.** Your pet's own bowl stands on a bought stainless steel plate, never on printed plastic.
- **Spills run off outside.** The top has no open holes, and its deep skirt covers the sides.
- **Long battery life, and easy charging.** The battery pack snaps out and charges from any USB-A charger with a USB-C cable.
- **Home receiver or LoRaWAN,** and you can switch it later without opening it.

There is no solar panel, because a bowl stands indoors.

```mermaid
flowchart LR
  A[Pet bowl scale] -- LoRa --> R[Home receiver]
  A -- LoRaWAN --> G[Gateway and network server]
  R --> D[Display and web page]
  R -- home Wi-Fi --> S[Boodskap]
  G --> S
```

## Contents

[How it fits together](#how-it-fits-together) · [Parts and cost](#parts-and-cost) · [Printing](#printing) · [Wiring](#wiring) · [Circuit board](#circuit-board) · [Loading the firmware](#loading-the-firmware) · [Assembly](#assembly) · [Setting it up](#setting-it-up) · [LoRaWAN](#using-a-lorawan-gateway) · [Battery life](#battery-life) · [Limits and cautions](#limits-and-cautions) · [Packaging](#packaging) · [To make this a product](#to-make-this-a-product)

## How it fits together

![Cutaway of the scale on the floor with a bowl of water on it](docs/images/cutaway.png)

![Exploded view of the scale with every part named](docs/images/exploded.png)

The pictures are drawn from the 3D model and show the wired version, without the [circuit board](#circuit-board). Small details on the bought boards are simplified, and the wires, screws, antenna and magnetic contacts are left out.

The top hangs on the free end of the load cell and touches nothing else. If somebody steps on it, it goes down 1.2 mm and rests on the walls and posts of the base, so the load cell is not bent further.

## Parts and cost

About **₹2,400** for the electronics and the battery, plus about ₹1,260 for the printed and metal parts, before delivery. The [receiver](https://github.com/boodskap/lora-receiver#parts-and-cost) costs about ₹3,100 and serves many sensors. These are prices from Indian shops, seen in December 2026. The ones marked "est." are our estimates. Check price and stock before you order.

| Part | Qty | About ₹ |
|---|---|---|
| Seeed XIAO nRF52840 with Wio-SX1262 kit, antenna included ([Robocraze](https://robocraze.com/products/seeed-studio-xiao-nrf52840-module-wio-sx1262-kit-for-meshtastic)) | 1 | 1,519 |
| Bar load cell, **10 kg**, 80 × 12.7 × 12.7 mm, two M5 and two M4 threaded holes 15 mm apart ([Robocraze](https://robocraze.com/products/10kg-load-cell); check the size and the holes with the shop) | 1 | 284 |
| HX711 load cell amplifier board ([ibots](https://ibots.in/?p=23808)) | 1 | 62 |
| LiPo cell 103450, 3.7 V 1800 mAh, with protection board, at most 50.5 mm long over everything ([Probots](https://probots.co.in/3-7v-1800mah-lipo-battery-103450-open-ended.html)) | 1 | 339 |
| TP4056 charger board, USB-C, with protection ([Robocraze](https://robocraze.com/products/tp4056-battery-charger-c-type-module-with-protection-1)). Or our own [board with a temperature sensor](https://github.com/boodskap/lora-receiver/tree/main/hardware/battery-pack-pcb), which stops charging when the cell is too hot or cold. Nobody has made or tested that one yet | 1 | 18 |
| Magnetic spring contact pair, 2-pin ([Probots](https://probots.co.in/2p-magnetic-spring-loaded-pogo-pin-male-female-connector-socket-2-54-mm-pitch-dip.html)) | 1 | 149 |
| Push button PBS-110, normally open, 7 mm thread ([FlyRobo](https://www.flyrobo.in/pbs-110-push-button-switch-press-through-green)) | 1 | 29 |
| Stainless steel plate with a rim, about 20 cm across and flat in the middle | 1 | 100 (est.) |
| Mild or stainless steel strip, 100 × 25 × 5 mm, with four holes | 1 | 60 (est.) |
| PETG filament, about 850 g, and 10 g of TPU 95A | | 900 (est.) |
| Screws: M5 × 16 countersunk (2); M4 × 20 pan head with washers (2); M3 × 16 with nuts (2); M3 × 10 pan head (14); M3 × 12 countersunk (1); M2.5 × 10 countersunk (4); M2.5 × 8 pan head (3); M2 × 6 pan head (3, for the circuit board) | | 100 (est.) |
| Food-safe neutral-cure silicone, heat-shrink | | 100 (est.) |

> **The battery cell's length:** ask the shop for it or measure it before you buy several: many are 51 to 54 mm and do not fit. Never press, bend or fold a cell to make it fit. If yours is longer, take type 103048 (48 x 30 x 10 mm, about 1500 mAh) or 103040 (40 x 30 x 10 mm, 1200 mAh), also with a protection board. The battery then lasts about a sixth or a third less.

You also need a soldering iron, a multimeter, and a drill for the steel strip.

## Printing

**Measure first.** Print [`00_fit_gauge_print_first.stl`](hardware/stl/00_fit_gauge_print_first.stl). The load cell and the steel strip should go end first through their openings, the magnetic contacts through the small slot, and the button's thread and the M5 and M4 screws through the round holes.

| File | Copies | Material and settings |
|---|---|---|
| `top` | 1 | PETG, 5 walls, **100% infill**. 216 mm across, about 520 g: print it overnight |
| `base` | 1 | PETG, 5 walls, **100% infill**, supports only where the slicer finds an overhang underneath, such as in the button's well. About 260 g |
| `bay_roof`, `spacer`, `pack_lock` | 1 each | PETG, 4 walls, 100% infill |
| `pack_shell` | 1 | PETG, 4 walls, 30% infill |
| `pack_cover` | 1 | PETG, 4 walls, 60% infill |
| `foot_print_16` | 16 | TPU 95A, solid |

0.4 mm nozzle, 0.2 mm layers. Do not use PLA: it slowly gives way under a constant load. The STL files already lie the right way up. The 3MF files hold all parts except the gauge on plates for a 256 mm bed, with these settings.

**The steel strip** is 100 × 25 × 5 mm. On its middle line, measured from one end, drill 3.6 mm at 4 mm and 95 mm, and 5.5 mm at 14.5 mm and 29.5 mm. Countersink the two 5.5 mm holes from below until the M5 heads lie flush. Take off all burrs.

If a bought part differs, change its size in [`base.part.txt`](hardware/source/base.part.txt). The source files are in the Partdown language of Claude's 3D Builds. For other CAD programs there is [a STEP file](hardware/pet_bowl.step).

## Wiring

Also as [a PDF](docs/wiring.pdf) for printing.

![Wiring diagram with every part named](docs/images/wiring.png)

| From | To |
|---|---|
| Load cell red | HX711 E+ |
| Load cell black | HX711 E− |
| Load cell white | HX711 A− |
| Load cell green | HX711 A+ |
| HX711 VCC, GND, DT, SCK | XIAO 3V3, GND, D6, D7 |
| Push button | XIAO D0 and GND |
| Cell + and − | TP4056 B+ and B− |
| TP4056 OUT+ and OUT− | Contacts in the pack's cover |
| Contacts in the bay roof | XIAO BAT+ and BAT− pads |

- **Cut the XIAO's D0 pin before you join the two boards.** The radio board has its own button and a 10 kΩ resistor on D0. Cut the pin flush with its black strip, so that it can't enter the radio board, and solder the button's wire to D0 on the XIAO itself. D0 is the first pin on the left with the USB socket at the top. Then check with a meter, with no battery and no USB: it must not show about 10 kΩ between D0 and 3V3. The button would work without the cut, but if it ever jams, the resistor would drain the battery.
- **Wire colours differ between makers.** Follow the seller's page. Or measure: on most cells the pair with the higher resistance is E+ and E−. If the weight goes down when you add something, A+ and A− are swapped. That does no harm, because the calibration corrects it.
- On some HX711 boards E− is not joined to GND. Check with a meter, and join them if needed.
- Before you glue the magnetic contacts, check that plus meets plus and that the halves attract each other.
- The BAT pads are under the XIAO. Solder them before the radio board covers them.

## Circuit board

The pictures of the board are [at the top of this page](#pet-bowl-scale).

The board replaces the wiring above and the HX711 board, because the HX711 chip sits on it. The radio boards are the same bought ones, and the program does not change. The pictures of the radio boards are simplified.

> [!IMPORTANT]
> This board has been designed and checked on a computer only. Nobody has made or tested one. Have someone qualified review it before you order it.

**Try its shape on paper first.** Print the [paper template](hardware/pcb/fabrication/pet_bowl_paper_template.pdf) on A4 at 100 % ("Actual size"), check its rulers, stick it on card, cut it out and lay it in the printed case. It shows the outline, the screw holes and the height, not the circuit.

**Files:** [`hardware/pcb`](hardware/pcb) is a KiCad 9 project. [`fabrication`](hardware/pcb/fabrication) holds the Gerber files for the board maker, the parts list, the placement file, the [schematic](hardware/pcb/fabrication/pet_bowl_schematic.pdf), the assembly drawing and the reports of the rule checks.

**To order:** 2 layers, 1.6 mm thick, 78 × 27 mm, lead-free finish. Fill in the shop's part numbers yourself, and look at the maker's preview for each part's direction. You solder the sockets and the two radio boards by hand.

**Check first:** the HX711 circuit follows the usual one of the bought boards. We could not open the maker's data sheet, so compare the two, and the pin order of the SS8550 you buy (1 B, 2 E, 3 C). Measure your radio kit too: the height of its sockets (8.5 mm) and the thickness of its boards (1.2 mm) are our estimates.

| Plug | For |
|---|---|
| J1, JST PH, 2 pins | Battery contacts in the bay roof, + and − |
| J2, JST XH, 4 pins | Load cell: E+ red, E− black, A− white, A+ green |
| J3, JST XH, 2 pins | Push button |

**Put it together**

1. Solder the small parts, or have the board maker do it. Then solder the sockets.
2. Solder a short stiff wire to each BAT pad under the XIAO, standing straight down. Put the XIAO on with the wires through the two inner holes. Check that they touch nothing else, solder the 14 pins and then the two wires, and cut them to 2 mm or less.
3. Solder two 1 × 7 pin rows for the LoRa board. Plug it on **face down, with its button at the end marked BUTTON**. The wrong way round puts the supply on the wrong pins. Fit the antenna.
4. Before the battery goes near it, check with a meter that BAT+ and GND, 3V3 and GND, and 5V and GND are not joined.
5. Power it from USB only at first, and load the program. The USB socket can't be reached once the board is in the base.
6. Lead the load cell's and the button's wires through the opening in the left back wall before you put their plugs on, and the battery contacts' wires along the groove in the bay roof to the back. The antenna goes out through the opening in the right back wall, along the outer wall.
7. Check the polarity of the battery plug with a meter. Push the plugs in with USB off. The board has a transistor against a swapped battery, but do not rely on it.
8. Turn the board over, so that **its parts face the floor**, and screw it onto the three posts at the back of the base with M2 × 6 screws. The XIAO's light then shines down the small shaft and through the thin window.

**What differs from the wired version:** D0 has no resistor from the LoRa board, so no pin is cut here. The load cell gets a steady 3.1 V in place of what the bought HX711 board gives. The base has places for both versions, and the same printed parts fit.

## Loading the firmware

The program loads from the Arduino IDE over USB-C, before you screw the top on. **Fit the antenna before you power the radio.**

1. In Preferences, add this board address: `https://files.seeedstudio.com/arduino/package_seeeduino_boards_index.json`
2. In Boards Manager, install **Seeed nRF52 Boards**. In Library Manager, install **RadioLib 8.0.0**.
3. Open `firmware/pet_bowl`, choose **Seeed XIAO nRF52840**, and upload. If the port does not appear, press the reset button twice quickly.

**Then give it the key of your home.** Until then it speaks with a key that is published in this repository, so anybody could pose as your sensor. On the receiver's page, open **Add a sensor** and press **Show the line**. With the sensor on USB, open the Serial Monitor, with line ending "New Line", send that line, and close the Serial Monitor again. You can do this now, before you close the case.

## Assembly

![The base with its top and the bay roof taken off](docs/images/base_open.png)

1. Test the electronics on the table first.
2. Lay the spacer on the steel strip, over the two 5.5 mm holes. Screw the load cell's **M5 end** onto it with the two M5 × 16 screws from below. The arrow on many cells points down at the free end. There is now a 0.6 mm gap under the free end: keep it clean, because the scale can't weigh if anything is stuck there.
3. Set the strip into the base. Two feet hold it: push an M3 × 16 screw through each foot, the floor and the strip, and put on the nuts.
4. Screw on the other fourteen feet with the M3 × 10 screws.
5. For the wired version. With the circuit board, see [its own steps](#circuit-board). Fix the button in its well with a ring of silicone under its edge. Press the radio into its place with the XIAO facing the thin window in the floor, and the HX711 board beside it. Fix both with dabs of silicone. Bend the button's lugs flat.
6. Run the antenna along the inside of the outer wall, away from the steel strip. Lead the wires through the openings in the walls, and fix them low, so that they do not touch the load cell or the top.
7. Glue one half of the magnetic contacts into the bay roof and solder its two wires. Lay a bead of silicone on the edge of the battery bay, and screw the roof on with the four M2.5 × 10 screws. This seal keeps water in the bay away from the electronics.
8. Build the battery pack: cell, charger board and contacts in the shell, then the cover with three screws. **Before you snap it in,** measure at its contacts that plus and minus are where the bay expects them. Then turn the lock bar over the corner of the pack and tighten its M3 × 12 screw, so that the bar no longer turns.
9. Put the top on. Screw it to the load cell's free end with the two M4 × 20 screws and washers. Tighten them gently, without twisting the cell. The top must not touch the base anywhere: push a strip of thick paper through the gap all around.
10. Fill the two screw holes level with silicone. Then set the steel plate on four dabs of silicone and let it cure for the time on the tube, away from your pet.

![The underside with the battery pack, the feet and the button's well](docs/images/underside.png)

**To take the pack out,** take the bowl off and turn the scale over. Loosen the screw of the lock bar and turn the bar aside. Put a finger into the recess at the pack's end, press the latch toward the pack and lift that end. The pack can't be charged while it is in the scale, and that is on purpose: no charging cable near a pet.

## Setting it up

Set up the [receiver](https://github.com/boodskap/lora-receiver) first. The scale gets its own card on the receiver's web page. The button and the light are on the underside. After any press the light blinks blue for 20 seconds. In that time, set the scale down on its place.

1. **Set the zero.** Take the bowl off. Hold the button until the light turns green, about 5 seconds, and let go. Set the scale down, with only its steel plate on it, and leave it alone for half a minute.
2. **Tell it what your bowl weighs.** On the card's settings, *Weight of the empty container* starts at 400 g and *Weight of a full one* at 1400 g. Weigh yours on a kitchen scale, empty and full, and type them in. Then press the button briefly, so that the scale fetches them.
3. **Calibrate.** Hold the button until the light turns green again and let go. Set the scale down, and stand the **full** bowl on the middle of it before the 20 seconds are over.
4. If you like, change *Refill when less than this is left*. 200 g is 200 ml of water.

After the 20 seconds the light answers: two green blinks for the zero, four for the calibration, five red ones if it did not work because something moved. You see it as a glow on the floor under the scale. If you miss it, look at the weight on the receiver's page.

A short press makes the scale report. To start all over, take the bowl off and hold the button for 15 seconds until the light turns red.

| Name | Meaning |
|---|---|
| `level_percent` | 100 for a full bowl |
| `refill` | True when less is left than you set |
| `weight_kg` | All that stands on the scale, above its zero |
| `battery_mv`, `battery_low` | Its battery |

The first two are left out while no bowl stands on it. The scale reports every 30 minutes, which you can change (`period_s`). For food and water, build two.

## Using a LoRaWAN gateway

You need a gateway in range and a network server, such as The Things Stack or ChirpStack 4. The firmware is set to India's IN865 band.

1. Connect the scale by USB and open the Arduino IDE's Serial Monitor, with line ending "New Line". Type `show` to see its DevEUI. Register it as an OTAA device, Class A, LoRaWAN 1.0.4 with regional parameters RP002-1.0.4. Then type:
   ```
   joineui 0000000000000000
   appkey  <the 32 digits from the network server>
   link lorawan
   ```
   Close the Serial Monitor, and it restarts and joins. `help` lists all commands.
2. Paste [`lorawan/payload_formatter.js`](lorawan/payload_formatter.js) into the network server, for uplinks and downlinks.
3. Settings can be sent as JSON, such as `{"refill_g": 300}` or `{"period_minutes": 60}`. `{"link": "receiver"}` moves it back to the home receiver.

## Battery life

Our estimate is **about a year, and perhaps 20 months at best** from one charge, with a reading every 30 minutes. It is worked out, not measured: about 0.7 mAh a day for the 48 reports, 0.4 mAh asleep, 0.1 mAh for the pack's own electronics, and about 1.2 mAh that the cell loses by itself, from about 1500 usable mAh. A weak radio link uses more, and the steel plate above the antenna may weaken it. The receiver says when the pack needs charging.

## Limits and cautions

- **Strength.** All of this is simulated, for good solid PETG at 40 °C, and not tested on a print. A 5 kg bowl, 20 mm off the middle, for five years: factor 3.6, sinking 0.2 mm. A 90 kg person stepping on it for a moment: factors from 2.1 (near the edge) to 3.5, and roughly 2.3 for the posts under the front, where the simulation is less exact. The steel strip under the load cell is needed: without it, the plastic slowly gave way. **It is not a step. Do not stand on it.** For the battery pack, the slots in the base that hold it carry a pull of 20 N with a factor of more than 7, and the lock bar a pull of 40 N with a factor of about 2.5. The screws were not simulated.
- **Before a pet uses it,** lean on it with your hands, then look for cracks and loose parts. Look again every month. Take it away at the first crack, tooth mark or loose foot.
- **It is not chew-proof.** There is nothing to pull on, but a determined dog can bite printed plastic. Do not leave it with a pet that chews hard things. A swallowed battery, magnet or screw needs a vet at once.
- **Keep the loose battery pack, its magnets and the small parts away from pets and children.** Always put the lock bar back and tighten its screw. Do not leave the bay open.
- **Water.** Drips and spills run off outside, and the underside stands 5 mm above the floor. A deeper puddle can reach the electronics. The button and the pack are not sealed against a jet or a bath. Never put it into a sink or dishwasher. If it got wet inside, take the pack out and let it dry open. Wash the bowl, and wipe the steel plate with a damp cloth.
- **Printed plastic is not food-safe.** Do not take off the steel plate, and do not put food on the top. If the silicone or the plate comes loose, fix it again with food-safe silicone.
- **Keep it level.** Your pet's bowl can still slide or be pushed off, as it can on the floor. The scale adds about 4 cm of height. Watch whether your pet likes that.
- **Accuracy.** Expect errors of some 10 to 20 g, which is our guess until it is measured. Load cells drift with temperature and under a constant load. If the empty scale no longer reads close to 0, set the zero again.
- **It is not a health monitor.** It says what is left in the bowl, not whether your pet ate or drank it: water also dries up and gets spilled. If your pet stops drinking or eating, call a vet. Do not rely on it to keep an animal supplied while you are away. A radio or a battery can fail, so have a person look in.
- **Battery.** Charge the pack where you can see it, on a hard surface, at room temperature and away from water and pets. Do not use a swollen, dented or unprotected cell. Do not carry a loose pack with keys or coins, because its contacts are live. Some of these charger boards do not charge from a USB-C to USB-C cable.
- **Privacy.** Readings to the home receiver are signed, so they cannot be forged without your key, but they are not encrypted. LoRaWAN encrypts them.

## Packaging

![The open box from above, with the pet bowl scale and its parts in their thermocol pockets](docs/images/packaging_open.png)

A snug cardboard box, 270 x 270 x 90 mm inside, with pockets cut from flat thermocol (EPS) sheets. [`packaging`](packaging) has the cutting files, full-size paper patterns and a packing guide, with notes on sending the battery. It is a design: nothing has been cut or drop-tested yet.

## To make this a product

**Untested so far:** everything on real hardware. Start with the load cell's size, the fit of the snap-out pack, a spill test with dyed water, the radio range with the antenna under a steel plate, the current while asleep, and the drift over some weeks with a full bowl on it.

**What to improve**

- Mould the housing in a tough, food-grade plastic, with a pressed steel top. Seal it with gaskets to a tested IP rating, and make the plate removable for washing.
- Test it with real dogs' and cats' bites, paws and claws, with drops, and with thousands of steps on the edge.
- Use a load cell with a data sheet, correct for temperature, and coat its joints against water.
- Give the battery bay a proper door with a captive screw. The lock bar here is only a small printed part.
- Take the next step from the circuit board: one board with its own certified radio module and the charger, and a rated connector in place of the magnetic contacts.
- Learn one pet's habits, and say so when it eats or drinks much less than usual. This needs trials with vets before anybody relies on it.
- Give each unit its own key at the factory. One shared `LINK_KEY` is only for a prototype. Add an update over the radio.

**Standards and approvals to look at in India.** This is a list to start from, not legal advice.

- Pets and food: ask a test laboratory which rules apply to things that stand under a pet's bowl. We found no answer to rely on.
- Radio: equipment type approval (ETA) from the Wireless Planning and Coordination wing, for the 865 to 868 MHz band.
- Weighing: the [Legal Metrology (Approval of Models) Rules, 2011](https://consumeraffairs.nic.in/organisation-and-units/division/legal-metrology/revised-procedure-for-model-approvals). Ask the department whether a household level indicator counts as a weighing instrument. This one must not be used to sell anything by weight.
- Battery: IS 16046 (IEC 62133) for the cell and pack, and UN 38.3 for sending it.
- Electrical safety, electromagnetic compatibility, protection against water (IP rating), and the rules for electronic and battery waste.

## In this repository

| Folder | What is in it |
|---|---|
| [`firmware/pet_bowl`](firmware/pet_bowl) | The program. `pet_bowl.ino`, `container_math.h` and `load_cells.h` are about the scale. `sensor_node.h` and `sensor_link.h` are shared with other sensor products and come from the [receiver's repository](https://github.com/boodskap/lora-receiver) |
| [`lorawan`](lorawan) | Payload formatter for The Things Stack and ChirpStack |
| [`hardware`](hardware) | STL, 3MF, STEP and source files, with the strength tests (`*.test.txt`) |
| [`hardware/pcb`](hardware/pcb) | Circuit board: KiCad project, order files and pictures |
| [`docs`](docs) | Wiring diagram and pictures |
| [`tests`](tests) | Checks that need no hardware: `tests/run.sh` |
| [`packaging`](packaging) | Cardboard box and thermocol insert: cutting files, paper patterns and the packing guide |

## License

[MIT](LICENSE). The program uses [RadioLib](https://github.com/jgromes/RadioLib), which has the MIT license too.
