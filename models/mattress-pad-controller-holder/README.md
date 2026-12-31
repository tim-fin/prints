# Mattress pad controller holder

Holds the wired controller of a heated mattress pad, and keeps a SwitchBot Bot's finger centered
on its ON/OFF button.
Status: **on hold, do not print v1.** Some sizes are still estimates. The owner is measuring them, and
the files will be updated before the first test print.

![Render of the tray, the cradle and the strap](images/holder.png)

Live design: https://claude.ai/artifact/77mJTpQrWR29DzpvXjLZwd

## Parts (no supports, about 59 g of PETG by estimate)

- **Tray:** grips the controller's rim. The dial, display and cable stay clear.
- **Cradle:** a snug pocket for the Bot. It slides 6 mm in total toward or away from the button,
  then two screws lock it. A 0.8 mm recess takes optional 1 mm foam tape.
- **Strap:** snaps over the Bot, because a press pushes the Bot up. Take it off to open the Bot's
  lid and change the battery. The Bot stays in place.

Also needed: 2 M3x8 button-head screws, 2 M3 heat-set inserts (5.7 mm long, 4.6 mm wide) and
4 stick-on rubber feet, 10 mm wide.

## Measurements (mm)

| Controller, measured by the owner | |
|---|---|
| Base | 86.11 wide, 111 long |
| Button center to front rim | 7.41 |
| Dial front edge to front rim | 30.15 |
| Cable block width | 37 |
| Height of front rim, button, dial | 18.11, 21, 46.4 |

The Bot is 43 x 37 x 24 by its published size. Its finger is 13.1 long and turns 7.8 above its base.

Two things are estimates that the test print checks: the curve of the controller's outline, traced
from a photo of the same model, and the height of the seam of the Bot's lid.

## Print

1. Open `release/v1/front-end-test.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
   It is the front of the tray with the real cradle and strap, about 44 g.
2. Load PETG Basic Black. Keep supports off. The file sets the walls and infill of each part.
3. Check the fit as below.
4. If it fits, print only the tray from `release/v1/holder.3mf`. The cradle and strap are done.

![Render of the front-end test](images/front-end-test.png)

## Check the test print

- The controller's front rim drops in without force and does not rock.
- The Bot fits its pocket, and its lid opens with the strap off.
- The strap snaps on and off by hand.
- The finger lands on the middle of the button, with the cradle somewhere inside its slide.

## Strength

In a simulation, the strap held a 20 N lift with a factor of 6.1, against a goal of 3. This is an
estimate for one part. It leaves out sudden and repeated loads, and nothing else was tested.
Keep the controller uncovered. A press toggles the pad, so the Bot cannot tell on from off.
