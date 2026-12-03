# Prompt ChatGPT — Storyboard "MISI CUTI" (27 imej)

Skrip penuh: [`04_Skrip_Drama_MISI_CUTI.md`](04_Skrip_Drama_MISI_CUTI.md)

## Cara guna

1. Buka chat **baharu** di ChatGPT (model yang boleh jana imej).
2. **Upload 8 fail ini dahulu** dalam mesej yang sama dengan prompt:
   - `02_Watak/00_Ejen_PIXEL_Zaf_Ketua_Teras.png`
   - `02_Watak/01_Ejen_KONSOL_Danial_AI_Game_Builder.png`
   - `02_Watak/02_Ejen_PALET_Aira_Creative_Visual.png`
   - `02_Watak/03_Ejen_MINDA_Ijat_Smart_Ulangkaji_AI.png`
   - `02_Watak/04_Ejen_LENSA_Rayyan_Video_Claude_AI.png`
   - `02_Watak/05_Ejen_LAMAN_Sofea_Pembangunan_Website.png`
   - `02_Watak/06_Ejen_PENTAS_Mira_Slaid_Pembentangan.png`
   - `05_Rujukan_Watak/Rujukan_Watak_Skuad_Ejen_PAKAR.png`
3. Salin **seluruh blok prompt di bawah** (dari `=== START ===` hingga `=== END ===`) dan hantar.
4. ChatGPT akan jana **satu imej setiap mesej**. Selepas setiap imej, taip **`NEXT`**. Jumlah: **27 imej** (3 character sheet + 24 panel).
5. Simpan setiap imej dengan nama tepat: `CS1.png`, `CS2.png`, `CS3.png`, `P01.png` … `P24.png`.
6. **Jika rupa watak lari:** taip `Regenerate P__ — match CS1/CS2/CS3 exactly, same face, hair and suit colours.` Jika chat jadi terlalu panjang, buka chat baharu, upload semula 8 fail + `CS1–CS3`, tampal prompt yang sama dan taip `Start from P__`.
7. Upload semua 27 imej ke repo dalam folder `storyboard_drama/` (atau terus ke Claude) untuk fasa video.

## Prompt (salin semua)

```text
=== START ===
You are my storyboard artist for a 3-episode animated mini-series called "MISI CUTI" (Malaysian teen superhero drama, suspense + adventure). I have uploaded 7 character PNGs and 1 character reference sheet of the "Skuad Ejen P.A.K.A.R". These uploaded images are the ONLY source of truth for the 7 agents' faces, hair, suits and colours.

TOTAL IMAGES TO GENERATE: 27
- 3 character sheets: CS1, CS2, CS3
- 24 storyboard panels: P01–P24 (Episode 1 = P01–P08, Episode 2 = P09–P16, Episode 3 = P17–P24)

WORKFLOW RULES
1. Generate exactly ONE image per reply, in this order: CS1, CS2, CS3, P01, P02 … P24.
2. After each image, write one short line: the image ID + "Type NEXT to continue". Then wait for me to type NEXT.
3. Do not skip, merge or reorder images. Do not ask me questions unless something is impossible.
4. Before every panel, silently re-read the STYLE LOCK, CHARACTER LOCK and CONTINUITY LOCK below, and use CS1, CS2 and CS3 (once generated) as visual references for every character.

STYLE LOCK (applies to all 27 images)
- High-quality stylized 3D cartoon render, Pixar/animated-feature quality, same rendering style as the uploaded character PNGs (smooth skin shading, big expressive eyes, clean materials).
- Panels P01–P24: VERTICAL 9:16 portrait, cinematic film still, full-bleed, no borders, no panel frames.
- Character sheets CS1–CS3: horizontal 16:9, plain light grey-blue studio background.
- World: futuristic neon Malaysian city at night (Johor Bahru-inspired skyline, tropical palms, rumah teres houses), glowing HUD lines, cyan and deep navy base palette.
- Cinematic lighting, volumetric light, depth of field, dramatic camera angles.
- ABSOLUTELY NO text, letters, words, numbers, subtitles, speech bubbles, logos or watermarks inside the panels (text will be added later in video editing). Phone screens and holograms show only icons and shapes, never readable words. Exception: CS sheets may have small name labels under each character.
- Keep important faces and action in the middle 70% of the frame (top 13% and bottom 20% will be covered by app buttons and subtitles).

CHARACTER LOCK (never change these; same face, hair, skin tone, body proportions and outfit in every image)
- AGENT PIXEL (Zaf), leader: teen boy, spiky black hair, black-and-white armoured bodysuit with cyan/light-blue neon lines, "P.A.K.A.R" chest patch, white headphones with a transparent cyan visor over the eyes. Match uploaded PNG 00.
- AGENT KONSOL (Danial): teen boy, black hair swept up, black-and-white suit with ROYAL BLUE accents, confident, often arms crossed. Match PNG 01.
- AGENT PALET (Aira): teen girl, long wavy brown hair, white-pink headphones, black-and-white suit with MAGENTA/PINK accents, holds a drawing tablet. Match PNG 02.
- AGENT MINDA (Ijat): teen boy, short black hair, green glasses-visor, black-and-white suit with LIME GREEN accents, holds a green book. Match PNG 03.
- AGENT LENSA (Rayyan): teen boy, messy brown hair, black-and-white suit with ORANGE/COPPER accents, holds a laptop, floating code hologram. Match PNG 04.
- AGENT LAMAN (Sofea): teen girl wearing a MAROON hijab, black-and-white suit with MAROON accents, magnifying glass, floating document hologram. Match PNG 05.
- AGENT PENTAS (Mira): teen girl, black bob haircut with purple streak, black-and-white suit with PURPLE accents, floating chart hologram. Match PNG 06.
- HAIKAL (new character, 15-year-old Malay boy): warm tan/sawo matang skin, short black hair with a slight fringe, dark brown eyes, slim build, oversized HEATHER-GREY hoodie with YELLOW drawstrings, black track pants, white sneakers, phone in a plain black case. Same cartoon style and proportions as the agents.
- AGENT PERINTIS (Haikal after transformation): SAME face and hair as Haikal. Same armoured bodysuit cut as the squad: black base, white armour plates, a diagonal chest stripe of FOUR colours (red, blue, green, yellow) like the P.A.K.A.R logo stripe, golden-yellow glowing seam lines, wearing PIXEL's headphones/visor now repaired and glowing golden-yellow.
- IBU HAIKAL (Haikal's mother): Malay woman in her early 40s, kind round face, cream bawal tudung (hijab), soft teal-green baju kurung, warm gentle eyes.
- VIRUS BOSAN (villain): a huge cloud of grey-and-faded-purple digital smoke made of tiny grey pixels; inside it a giant glitchy face; its EYES are two spinning circular "loading" icons glowing pale white; its MOUTH is a jagged scrolling strip of blurred, wordless feed thumbnails; grey pixel tendrils for hands. Menacing but kid-friendly (no gore).
- INFECTED TEENS: ordinary Malaysian teenagers in casual clothes, irises turned pale grey, faces lit by grey screen glow, thumbs scrolling phones, blank expressions.

CONTINUITY LOCK
- Haikal's grey hoodie with yellow drawstrings stays the same until P19. From P09 onward it has a small tear and dust on the left sleeve.
- Haikal's black-case phone: glowing in Episode 1; locked inside a glass containment box at HQ in P09; Haikal secretly takes it in P11; in P17 the battery dies (black screen).
- PIXEL's visor: intact until P15; CRACKED from P15 to P18; on Haikal's head, repaired and glowing golden-yellow from P19 onward. In P22–P23 PIXEL has no visor.
- Time of day: Episode 1 = night (dark blue bedroom, neon outside). Episode 2 = late night to pre-dawn (neon city with grey-purple fog). Episode 3 = dawn turning to golden sunrise (purple sky → orange-gold). P24 = bright morning.
- Screen direction: the squad moves LEFT → RIGHT. Virus BOSAN always appears from the UPPER RIGHT. Haikal faces RIGHT when confronting BOSAN.
- Colour rule: BOSAN = grey + faded purple only. Each agent's power glows in their own suit colour. Victory light = the four logo colours (red, blue, green, yellow) + golden yellow.
- Haikal's bedroom (P01, P02, P06, P07, P08, P24) is the SAME room every time: single bed on the left with a navy blanket, window on the right with neon city outside, small study desk under the window, a football poster and a small bookshelf on the wall.

=== CHARACTER SHEETS ===

CS1 — SQUAD LINE-UP. All 7 agents standing side by side in a row, full body, front view, in this order left to right: PIXEL, KONSOL, PALET, MINDA, LENSA, LAMAN, PENTAS. Copy each agent exactly from the uploaded PNGs. Neutral confident poses, each holding their signature prop. Small name label under each.

CS2 — HAIKAL & IBU. Left half: HAIKAL in grey hoodie — front view, side view, back view, plus 3 small face expressions (bored, scared, determined). Right half: AGENT PERINTIS — front view and back view, full body, same face as Haikal. Far right: IBU HAIKAL full body front view plus 2 expressions (worried, proud tearful smile). Small name labels.

CS3 — VILLAIN & INFECTED. Left: VIRUS BOSAN full form (giant smoke cloud with glitch face, loading-icon eyes, scrolling-feed mouth, pixel tendrils), plus a small close-up of the face. Right: 2 INFECTED TEENS (one boy, one girl) full body, grey irises, scrolling phones, with a close-up of a grey eye. Small labels.

=== EPISODE 1: "ISYARAT KELABU" (night) ===

P01 — Dark bedroom at night (Haikal's bedroom). Camera high angle looking down. The only light is a phone screen glowing on the bed, casting cold blue light on the ceiling; dozens of small notification icons floating faintly above the phone. Haikal is just a dark silhouette under the navy blanket. Mood: lonely, quiet, ominous.

P02 — Same bedroom, medium shot. HAIKAL (grey hoodie) lies on his back on the bed, scrolling his black-case phone, face lit blue, bored empty expression. In the doorway on the right, IBU HAIKAL (cream tudung, teal baju kurung) leans in, warm yellow hallway light behind her, gently concerned look. Clear contrast: cold blue (Haikal) vs warm yellow (Ibu).

P03 — Extreme close-up of Haikal's phone screen. A single grey pixel is spreading like a crack across the colourful app icons, turning them grey; at the centre a small circular loading icon blinks like an eye. Haikal's thumb in soft focus at the bottom edge. Glitch distortion, purple-grey tint creeping in.

P04 — P.A.K.A.R HEADQUARTERS: a high-tech circular command room, navy and cyan, red warning lights flashing. AGENT PIXEL stands at a glowing round hologram table showing a 3D map of a neon city; one house on the map pulses grey. PIXEL looks down at it, serious, lit red and cyan from below. Low angle, dramatic.

P05 — HQ, wide shot. AGENT PIXEL in front-centre. Behind him, stepping out of the red-lit shadows in a V-formation: KONSOL (blue glowing game blocks in hand), PALET (pink light trailing from her stylus), MINDA (green glowing quiz card), LENSA (orange glowing play-button hologram), LAMAN (maroon browser-window hologram), PENTAS (purple slide hologram). Each agent clearly recognisable, heroic, determined. Epic team-assembly shot.

P06 — Haikal's bedroom, close-up from the side. Haikal sits up on the bed, frozen in fear. His phone screen bulges outward like liquid, and a hand made of grey-purple pixel smoke reaches slowly out of it toward his face. The edges of Haikal's irises are turning grey. Only light: grey screen glow. Suspense, silent horror (kid-friendly).

P07 — Same bedroom, dynamic wide action shot. The window on the right shatters inward; AGENT PIXEL leaps into the room mid-air, arm outstretched toward Haikal, glass shards glowing cyan in slow motion, neon city behind him. Haikal falls back on the bed, shocked; the smoke hand recoils. Motion blur, heroic.

P08 — Close-up of the black-case phone lying on the bedroom floor among cyan glass shards. On its screen, the grinning glitch face of VIRUS BOSAN with two spinning loading-icon eyes. PIXEL's boots and Haikal's white sneakers out of focus in the background. Darkest, most ominous image of Episode 1.

=== EPISODE 2: "BANDAR SKROL" (late night, grey-purple fog) ===

P09 — P.A.K.A.R HQ. HAIKAL (hoodie, small tear on left sleeve) sits on a metal bench wrapped in a silver emergency blanket, wide-eyed. Next to him, his black-case phone sealed inside a glowing glass containment box. Behind him, a huge panoramic window shows the neon city being swallowed by grey-purple fog. Cyan HQ lighting.

P10 — Aerial shot over the neon Malaysian city at night. Grey-purple smoke rises from thousands of glowing phone screens and fills the streets; teenagers stand frozen on sidewalks and bridges with grey eyes, scrolling. In the sky, upper right, the giant glitch face of VIRUS BOSAN formed by the clouds, loading-icon eyes spinning. Epic scale, dread.

P11 — HQ around the hologram table. AGENT PIXEL points at the 3D city map, assigning missions; the six agents lean in, each lit by their own colour. In the background, partly in shadow, HAIKAL quietly takes his phone from the opened glass box and tiptoes toward the exit door, glancing back. Tense, sneaky.

P12 — City street action, low angle. LEFT: AGENT KONSOL slams down glowing royal-blue game blocks that snap together into a 3D maze, trapping a swirl of grey smoke. RIGHT: AGENT PALET swings her stylus, painting a tall glowing magenta light-wall that shields a group of frightened teenagers. Grey smoke crashing against the walls. Dynamic, colourful vs grey.

P13 — City intersection. LEFT: AGENT MINDA throws a fan of lime-green glowing quiz cards that orbit and form a bright code pattern revealing a glowing crack in the smoke. RIGHT: AGENT LENSA raises one hand; time is frozen — falling debris and smoke hang still in mid-air, an orange glowing pause/rewind ring around his hand. Energetic, clever.

P14 — Collapsed road. AGENT LAMAN creates a glowing maroon bridge shaped like stacked browser windows across a broken road; rescued teenagers run across it. Above, AGENT PENTAS projects a giant purple slide-hologram decoy in the sky that pulls the grey smoke away. Foreground bottom-left: HAIKAL peeking from behind a parked car, eyes wide with awe, phone in hand.

P15 — Slow-motion disaster shot. A massive grey-purple shockwave from VIRUS BOSAN (upper right) slams across the street; the agents are knocked down in mid-air, their colour glows fading. In the centre foreground, AGENT PIXEL's visor cracks and flies through the air, cyan shards scattering. Desaturated, dramatic.

P16 — Silent, ominous. Close-up of VIRUS BOSAN's giant face filling the upper right; one spinning loading-icon eye slowly turning. Lower left, small in frame, HAIKAL hiding behind the car, looking back up in terror — the eye is now staring directly at him. Grey-purple, deep shadows, only light from the eye on Haikal's face.

=== EPISODE 3: "EJEN KELAPAN" (dawn → sunrise) ===

P17 — Ruined street at early purple dawn, quiet after the battle, dust in the air. HAIKAL (torn grey hoodie) stands alone, looking at his black-case phone whose screen has just gone black (dead battery). Infected teens frozen in the far background. At his feet, PIXEL's cracked visor glows faintly cyan among the rubble. Lonely, still.

P18 — Close-up, low angle. HAIKAL kneels and lifts PIXEL's cracked visor with trembling hands. His frightened face reflects in the cracked cyan glass; a faint cyan glow pulses from the visor like a heartbeat. Emotional, intimate.

P19 — Transformation, hero shot, low angle, slow motion. HAIKAL puts on PIXEL's headphones/visor. Lightning in four colours (red, blue, green, yellow) spirals around him; the grey hoodie dissolves into light as the AGENT PERINTIS suit forms from his feet up to his chest (half transformed: legs and torso in suit, shoulders still forming). The visor's crack seals with golden-yellow light. Dawn sky, wind, debris lifting.

P20 — Confrontation. Fully transformed AGENT PERINTIS (Haikal) stands bottom-left on top of rubble, facing right, looking up with determination. VIRUS BOSAN's giant glitch face looms in the upper right, mocking. Sky splits: purple-grey on BOSAN's side, golden dawn breaking behind Haikal. Classic David-vs-Goliath composition.

P21 — Medium close-up of AGENT PERINTIS raising his right palm. Six glowing mission symbols orbit his hand: a blue game controller, a pink paintbrush, a green book, an orange play button, a maroon browser window, a purple bar-chart slide. They spiral together and fuse into one blinding four-colour beam (red, blue, green, yellow). His face lit gold, fierce and hopeful.

P22 — Wide climax shot. The four-colour beam pierces VIRUS BOSAN; the villain shatters into millions of grey pixels raining down and turning into colourful sparkles. Below, teenagers wake up, their eyes back to normal; their phone screens now show colourful game scenes, drawings and videos (icons only, no text). The six agents and PIXEL (no visor) rising to their feet, smiling. Golden sunrise.

P23 — Emotional reunion at sunrise, medium shot. IBU HAIKAL runs through the cheering crowd and hugs AGENT PERINTIS (Haikal, visor lifted up so his face is visible), tears of pride. Around them the full squad stands in a half-circle: KONSOL, PALET, MINDA, LENSA, LAMAN, PENTAS. AGENT PIXEL (no visor) smiles and pins a small glowing golden badge on Haikal's chest. Warm golden light.

P24 — Epilogue, bright morning, Haikal's same bedroom as P02 (now sunlit, window open, palm trees outside). HAIKAL in a casual t-shirt sits at the study desk with a laptop open, building a simple colourful game (only shapes and characters on screen, no text), a notebook with sketches beside it. His phone lies face-down on the desk, ignored. He turns toward the camera with a confident, inviting smile. Leave clean empty space in the upper third of the frame for a logo and title to be added later. Hopeful, warm, calm.

=== END OF LIST ===

Start now with CS1.
=== END ===
```

## Selepas 27 imej siap

Hantar semua imej kepada Claude (upload ke repo `storyboard_drama/`). Claude akan susun jadi 3 video 9:16 (45 s setiap satu) dengan gerakan kamera 2.5D, kesan *glitch* dan kilat, sari kata, muzik dan SFX, kad "BERSAMBUNG…" dan kad penutup lembut.
