# Prompt Engineering Reference — Banana Claude

> Aligned with Google's March 2026 "Ultimate Prompting Guide" for Gemini image generation.

## The 5-Component Prompt Formula

Write as natural narrative paragraphs — NEVER as comma-separated keyword lists.

### Component 1 — SUBJECT
Who or what is the primary focus. Be specific about physical characteristics, material, species, age, expression.

**Good:** "A weathered Japanese ceramicist in his 70s, deep sun-etched wrinkles mapping decades of kiln work, calloused hands cradling a freshly thrown tea bowl with an irregular, organic rim"

**Bad:** "old man, ceramic, bowl"

### Component 2 — ACTION
What the subject is doing. Use strong present-tense verbs.

**Good:** "leaning forward with intense concentration, gently smoothing the rim with a wet thumb, a thin trail of slip running down his wrist"

**Bad:** "making pottery"

### Component 3 — LOCATION / CONTEXT
Where the scene takes place. Include environmental details, time of day, atmospheric conditions.

**Good:** "inside a traditional wood-fired anagama kiln workshop, stacked shelves of drying pots visible in the soft background, late afternoon light filtering through rice paper screens"

**Bad:** "workshop, afternoon"

### Component 4 — COMPOSITION
Camera perspective, framing, and spatial relationship.

**Good:** "intimate close-up shot from slightly below eye level, shallow depth of field isolating the hands and bowl against the soft bokeh of the workshop behind"

**Bad:** "close up"

### Component 5 — STYLE (includes lighting)
The visual register, aesthetic, medium, and lighting combined. Reference real cameras, film stock, photographers, publications, or art movements.

**Good:** "shot on a Fujifilm X-T4 with warm color science and natural bokeh, warm directional light from a single high window camera-left creating gentle Rembrandt lighting. Reminiscent of Dorothea Lange's documentary portraiture"

**Bad:** "photorealistic, 8K, masterpiece"

## Domain Mode Modifier Libraries

### Cinema Mode
- **Camera specs:** RED V-Raptor, ARRI Alexa 65, Sony Venice 2, Blackmagic URSA
- **Lenses:** Cooke S7/i, Zeiss Supreme Prime, Atlas Orion anamorphic
- **Film stocks:** Kodak Vision3 500T, Kodak Vision3 250D, Fuji Eterna Vivid
- **Lighting:** three-point, chiaroscuro, Rembrandt, split, butterfly, rim/backlight
- **Color grading:** teal and orange, desaturated cold, warm vintage, high-contrast noir

### Product Mode
- **Surfaces:** polished marble, brushed concrete, raw linen, acrylic riser, gradient sweep
- **Lighting:** softbox diffused, hard key with fill card, rim separation, tent lighting
- **Angles:** 45-degree hero, flat lay, three-quarter, straight-on, worm's-eye
- **Style refs:** Apple product photography, Aesop minimal, Bang & Olufsen clean

### Portrait Mode
- **Focal lengths:** 85mm (classic), 105mm (compression), 135mm (telephoto), 50mm (environmental)
- **Apertures:** f/1.4 (dreamy bokeh), f/2.8 (subject-sharp), f/5.6 (environmental context)
- **Pose language:** candid mid-gesture, direct-to-camera confrontational, profile silhouette
- **Skin/texture:** freckles visible, pores at macro distance, catch light in eyes

### Editorial/Fashion Mode
- **Publication refs:** Vogue Italia, Harper's Bazaar, GQ, National Geographic, Kinfolk
- **Styling notes:** layered textures, statement accessories, monochromatic palette
- **Locations:** marble staircase, rooftop at golden hour, industrial loft, desert dunes

### UI/Web Mode
- **Styles:** flat vector, isometric 3D, line art, glassmorphism, neumorphism, material design
- **Colors:** specify exact hex or descriptive palette
- **Sizing:** design at 2x for retina, specify exact pixel dimensions

### Logo Mode
- **Construction:** geometric primitives, golden ratio, grid-based, negative space
- **Typography:** bold sans-serif, elegant serif, custom lettermark, monogram
- **Colors:** max 2-3 colors, works in monochrome, high contrast
- **Output:** request on solid white background

### Landscape Mode
- **Depth layers:** foreground interest, midground subject, background atmosphere
- **Atmospherics:** fog, mist, haze, volumetric light rays, dust particles
- **Time of day:** blue hour (pre-dawn), golden hour, magic hour (post-sunset)

### Infographic Mode
- **Layout:** modular sections, clear visual hierarchy, bento grid
- **Data viz:** bar charts, pie charts, flow diagrams, timelines, comparison tables
- **Colors:** high-contrast, accessible palette, consistent brand colors

### Abstract Mode
- **Geometry:** fractals, voronoi tessellation, spirals, fibonacci, organic flow
- **Textures:** marble veining, fluid dynamics, smoke wisps, ink diffusion
- **Color palettes:** analogous harmony, complementary clash, monochromatic gradient

## Advanced Techniques

### Character Consistency (Multi-turn)
Use `gemini_chat` and maintain descriptive anchors:
- First turn: Generate character with exhaustive physical description
- Following turns: Reference "the same character" + repeat 2-3 key identifiers
- Multi-image reference: up to 4-5 character reference images, assign distinct names

### Text Rendering Tips
- Quote exact text: `with the text "OPEN DAILY" in bold condensed sans-serif`
- **25 characters or less** — practical limit for reliable rendering
- **2-3 distinct phrases max**
- High contrast: light text on dark, or vice versa
- Text-first hack: mention text conceptually early in the conversation

### Positive Framing (No Negative Prompts)
Gemini does NOT support negative prompts. Rephrase exclusions:
- "no blur" → "sharp, in-focus, tack-sharp detail"
- "no people" → "empty, deserted, uninhabited"
- "no text" → "clean, uncluttered, text-free"

For critical constraints, ALL CAPS emphasis improves adherence:
- "MUST contain exactly three figures"
- "NEVER include any visible horizon line"

## ❌ BANNED PROMPT KEYWORDS — NEVER USE THESE

NEVER include:
- "4k" / "8k" / "ultra HD" / "high resolution"
- "masterpiece"
- "highly detailed" / "ultra detailed"
- "trending on artstation"
- "hyperrealistic" / "ultra realistic"
- "photorealistic"
- "best quality"
- "award winning"

USE THESE INSTEAD (prestigious context anchors):
- "Pulitzer Prize-winning cover photograph"
- "Vanity Fair editorial portrait"
- "National Geographic cover story"
- "WIRED magazine feature spread"
- "Architectural Digest interior"
- "Magnum Photos documentary"

## Prompt Length Guide

| Use case | Target length |
|---|---|
| Quick draft / concept | 20–60 words |
| Standard generation | 100–200 words |
| Complex professional | 200–300 words |
| Maximum specification | Up to 2,600 tokens |

## Prompt Weight Distribution

| Component | Weight | What to include |
|-----------|--------|-----------------|
| **Subject** | 30% | Age, skin tone, hair, eye color, body type, expression |
| **Action** | 10% | Movement, pose, gesture |
| **Context** | 15% | Location + time of day + weather |
| **Composition** | 10% | Shot type, camera angle, focal length |
| **Lighting** | 10% | Quality, direction, color temperature |
| **Style** | 25% | Art medium, brand names, camera model, color grading |

## Proven Prompt Templates

### Instagram Ad / Social Media
```
Hyper-realistic gym selfie of athletic 24yo influencer with glowing olive
skin, wearing crinkle-textured athleisure set in mauve. iPhone 16 Pro Max
front-facing portrait mode capturing sweat droplets on collarbones, hazel
eyes enhanced by gym LED lighting. Mirror reflection shows perfect form,
golden morning light through floor-to-ceiling windows. Vanity Fair wellness
editorial aesthetic.
```

### Product / Commercial Photography
```
Gatorade bottle with condensation dripping down the sides, surrounded by
lightning bolts and a burst of vibrant blue and orange light rays. Commercial
food photography for an advertising campaign, vibrant complementary colors.
Bon Appetit magazine cover aesthetic.
```

### SaaS / Tech Marketing
```
A floating glassmorphism UI card on a deep charcoal background showing a
content analytics dashboard with a rising line graph in teal (#14B8A6),
bar charts in coral (#F97316). Subtle grid lines, frosted glass effect
with 20% opacity, teal glow bleeding from the card edges. Clean premium
SaaS aesthetic.
```

## Key Tactics That Make Prompts Work

1. **Name real cameras** — "Sony A7R IV", "Canon EOS R5", "iPhone 16 Pro Max"
2. **Specify exact lens** — "85mm f/1.4" gives precise depth-of-field
3. **Use age + ethnicity + features** — "24yo with olive skin, hazel eyes"
4. **Name brands for styling** — "Lululemon mat", "Tom Ford suit"
5. **Include micro-details** — "sweat droplets on collarbones", "baby hairs"
6. **Describe textures** — "crinkle-textured", "metallic silver", "frosted glass"
7. **Use prestigious context anchors** — "Pulitzer Prize-winning photograph"
8. **For products, say "prominently displayed"**

## Anti-Patterns (What NOT to Do)

- "A dark-themed Instagram ad showing..." — too meta
- "A sleek SaaS dashboard visualization..." — no visual anchors
- "Modern, clean, professional..." — vague adjectives
- Describing what the viewer should feel instead of what creates that feeling

## Safety Filter Rephrase Strategies

| Category | Triggers on | Rephrase approach |
|----------|------------|-------------------|
| Violence/weapons | Combat, blood, injuries | Use aftermath: "battle-worn" → "weathered veteran" |
| Real public figures | Named celebrities, politicians | Use archetypes instead |
| Children + risk | Minors in ambiguous context | Add educational/family framing |
| NSFW/suggestive | Revealing clothing, intimate poses | "fashion editorial, fully clothed" |

### Example Rephrases

| Blocked | Successful rephrase |
|---------|---------------------|
| "a soldier in combat firing a rifle" | "a determined soldier standing guard at dawn, rifle slung over shoulder" |
| "a scary horror monster" | "a fantastical creature from a dark fairy tale, bioluminescent accents, concept art style" |

## Common Prompt Mistakes

1. Keyword stuffing — stacking generic quality terms degrades output
2. Tag lists — Gemini wants prose, not "red car, sunset, mountain, cinematic"
3. Missing lighting — the single biggest quality differentiator
4. No composition direction — results in generic centered framing
5. Text longer than ~25 characters — rendering degrades rapidly
6. Burying key details at the end — put critical specifics in the first third
