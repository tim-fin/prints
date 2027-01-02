# Mattress pad controller holder

Holds the wired controller of a heated mattress pad, and keeps a SwitchBot Bot's finger centered
on its ON/OFF button.
Status: **v1 not sliced since its last change, not printed yet.** Print the
[insert hole test](../insert-hole-test/) first. The tray's insert holes are 3.6 mm until that test picks a size.

![Render of the tray, the cradle and the strap](images/holder.png)

Live design: https://claude.ai/artifact/77mJTpQrWR29DzpvXjLZwd

## Parts (no supports, about 63 g of PETG by estimate)

- **Tray:** grips the controller's rim. The dial, display and cable stay clear.
- **Two latches:** turn by hand over the ledge at the controller's sides, and hold it down. Turn them
  away to lift it out.
- **Cradle:** a snug pocket that narrows toward the base as the Bot does. It slides 6 mm in total toward or away from the button,
  then two screws lock it. A 0.8 mm recess takes optional 1 mm foam tape.
- **Strap:** snaps over the Bot, because a press pushes the Bot up. Take it off to open the Bot's
  lid and change the battery. The Bot stays in place. Its hooks and their windows have matching
  sloped tops, so the windows print without sagging.

Also needed: 4 M3x8 button-head screws, 4 M3 washers and 4 heat-set M3 inserts, 5 mm long and 4 mm
across. Two sets lock the cradle and two hold the latches. 4 stick-on rubber feet, 10 mm wide, are optional.

## Measurements (mm, by the owner)

| Controller | |
|---|---|
| Outline | traced on paper and flattened, 86.09 x 111.73 on the tracing |
| Base | 86.11 to 86.48 wide, 111 long with the cable neck |
| Button center to front rim | 7.41 |
| Button edge to the rim, each side | 13.72, so it is centered |
| Dial front edge to front rim | 30.15 |
| Height of front rim, side rim, button, dial | 18.11, 18.24, 21, 46.4 |
| Feet | none |
| Flat ledge at the sides | about 5.5 wide, read from a photo |

| SwitchBot Bot | |
|---|---|
| Body | 43.32 x 36.5 x 23.82 |
| Just above the sloped bottom edge | 42.22 x 36.3 |
| Flat that touches the table | 39.08 x 33.52 |
| Base to lid seam | 13.16. The pocket walls stop at 12.4 |
| Finger | 4.3 wide, centered |

By the maker, the finger is 13.1 long and turns 7.8 above the Bot's base. How far it reaches during a
press is not published, so the cradle slides 3 mm each way to set it.

## Print

1. Open `release/v1/front-end-test.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
   It is the front of the tray with the real cradle, strap and latches, about 48 g.
2. Load PETG Basic Black. Keep supports off. The file sets the walls and infill of each part.
3. Check the fit as below.
4. If it fits, print only the tray from `release/v1/holder.3mf`. The cradle, strap and latches are done.

![Render of the front-end test](images/front-end-test.png)

## Check the test print

- First, the strap snaps on and off by hand. Its hooks have 0.2 mm of room.
- The controller's front rim drops in without force and does not rock.
- The Bot fits its pocket, and its lid opens with the strap off.
- The inserts hold when the screws are tight.
- Each latch turns by hand, rides onto the ledge and presses the controller down. Tighten its screw
  until it turns stiffly. Its tip stays clear of the sloped part.
- The finger lands on the middle of the button, with the cradle somewhere inside its slide.

## Strength

In a simulation, the strap held a 20 N lift with a factor of 6.0, against a goal of 3. A latch held 30 N
at its tip with a factor of 4.3, against the same goal. These are estimates for single parts. They
leave out sudden and repeated loads, and the inserts' grip was not tested.
Keep the controller uncovered. A press toggles the pad, so the Bot cannot tell on from off.
