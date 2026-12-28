# The blank line - delivery note

**Idea.** The horizontal cut in the GDZ mark is a blank line on paper. Each scene is sliced along it, the slot holds the next sentence, the sentence is sliced too, and the last pair of halves closes as the logo. Without this logo the film has no transitions and no ending.

**Beats and what each buys**
1. Jar on tape: a real product with a home-made name.
2. "On paper, it doesn't exist.": the gap is felt.
3. Form, same handwriting, stamp: the name becomes a company (business registration).
4. Label prints in inks: the company gets a face (graphic design).
5. Phone shop, one order: it sells (web).
6. Stock screen drops from 5 to 4 as the jar leaves: the system keeps count (software).
7. "What's yours called?": the blank belongs to the viewer. Halves close, logo, address.

**Real:** the logo shapes and colours (traced from the supplied file), its typeface (Archivo Italic 800 and 600), the services shown, the registration steps from consulting.html (name search, certificate, TPIN), the web address.
**Rebuilt:** the right edge of GLAMIFIED and the last A of ZAMBIA, clipped in the supplied export. See `assets/logo-complete.svg`.
**Illustrative:** Chipo's Honey, its label, shop, stock screen, price, Mutale and Mkushi are invented. The form is a prop, not a PACRA or ZRA document.
**Generated:** the jar, phone, shelf, bench and paper photographs were made with an image model (Magnific). All text, labels and screens on them are drawn in code.
**Sound:** synthesised in `score.py`. No samples and no licences to clear. No voiceover.

## Checks
| gate | result |
|---|---|
| G0 render exists | PASS, 27.60 s, audio present |
| G1 proof readable | by eye: the product name, price, button, stock count and order rows read at full size; the smallest form caption is about 0.035 H in the wide shot but is read in the macro first |
| G2 no empty frame | PASS |
| G3 end card | PASS, end hold 0.80 s, final shot 1.83 s = 7 % (look.py counts from the last event; from the last slice the ending is 4.8 s = 17 %) |
| G4 one hero per frame | by eye: yes; the shelf shot carries two linked points (the jar leaving, the number) |
| G5 no page chrome | PASS. First run failed on the paper form's ruled lines and a jar label. Those are props in the scene, so they are marked `data-ui`, which exempts them from the lint |

Motion self-test: PASS, 12 samples, 0 mismatches (run before the final change of copper colour). Loudness -14 LUFS class; mean motion 3.4, calmer than the study band (4.4-9.8), chosen so it reads on a muted phone.

## What I would still improve
- A Zambian voice reading the lines; the free voice quota was not available.
- Real client work in place of Chipo's Honey once a client agrees.
- The photographs are upscaled from 1024 px, so the closest macro shots are a little soft.
