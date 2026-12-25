# Video format

Version 1.0 · 25 December 2026. The default for narrated videos about the author's papers and projects. The author may change any item for a given video.

## 1. First screen (about 4 seconds)

- Paper or project title, large and centred.
- Below it: `Leo H. M. Arruda · <date>`. The date is that of the released version the last screen cites.

## 2. Last screen (about 5 seconds)

- Title again.
- One line stating the result with its true status (for example "A candidate proof for ...").
- `Leo H. M. Arruda · <archive> (<version>): <DOI>`. Without a DOI, omit that part.

No separate disclaimer screens. Status wording such as "candidate proof" stays in the result line, captions and narration, and no line may claim more than the source does.

## 3. Voice

- Kokoro, voice `am_michael`, through `SHARED/tts/`. The speed may be raised to fit the length (1.13 in the first video).
- The author's name is passed as sounds, not spelling: `Leo Arruda` → `lˈiːoʊ ɑːɹˈuːdə` ("LEE-oh ah-ROO-da").

## 4. Picture

Manim Community (`SHARED/manim/`), dark background, 1920×1080 at 60 fps.

## Reference

`math_Toeplitz/public_repos/math_manuscript_polygonal_pairing/animation/`: `scene.py` (screens) and `narration.py` (voice, name override and line timing).
