# Combat-rendering acceptance references

## Sorting and anchoring

Reference: [Unity — 2D in Unity: Tech Art Essentials](https://learn.unity.com/article/2d-in-unity-tech-art-essentials), especially Draw order, Transparency Sort Mode, and Sorting Groups. The useful principle is stable sorting along the scene's visual depth axis, with a character grouped as one body rather than interleaved with another. In this project, the simulation's ground point is the authority; its projection determines body order. Equal-depth actors get a repeatable tie-break. Labels and warnings stay in their legibility layer. The rule path, touch geometry, and camera zoom remain unchanged.

## Feedback and contact

Reference: [Riot Art Education — Visual Effects](https://www.riotgames.com/en/artedu/visual-effects). The useful principle is to keep effects restrained, attributable, and representative of real game state. For each actual contact, capture the committed target and result in order. The effect must distinguish a shield block, the door, and chef damage; a visible pulse may summarize repeated same-target hits but cannot erase any actual damage. The attack's preparation/impact/recovery sequence uses the real source frames and the committed event, not an artificial global-speed adjustment. Where a source has no independent contact drawing, record that limitation.

## Same-speed walking reference

Bishop, Pai and Schmitt (2008), [Whole Body Mechanics of Stealthy Walking in Cats, PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0003808), supporting videos S1 and S2. The paper describes two walks at the same speed with different limb flexion and body heights.

- [S1 low posture, public video mirror](https://commons.wikimedia.org/wiki/File:Whole-Body-Mechanics-of-Stealthy-Walking-in-Cats-pone.0003808.s001.ogv)
- [S2 more extended posture, public video mirror](https://commons.wikimedia.org/wiki/File:Whole-Body-Mechanics-of-Stealthy-Walking-in-Cats-pone.0003808.s002.ogv)

Direct supplementary URLs were not accessible to the text reader. The public mirrors were actually opened and their players started: the decoded playback state reached 4.83 of 11.645 s and 4.71 of 11.912 s, respectively, non-paused with readyState 4. Playback availability is verified. This is not a frame-by-frame visual gait analysis, and no original video or frames were saved or copied. The design implication comes from the paper: stealthy posture should not simply be simulated by accelerating the same sprite or distorting the body; genuine new movement drawings must preserve ground support and posture-specific silhouette.

## Test gate

Actual 320×568 and 390×844 native touch entries, controlled dense fixtures explicitly labeled, committed event/body/target timestamps, numeric source/destination geometry, unchanged rule outcomes and exact save recovery. A model-only fixture is not a natural match; a support-box boundary is not the semantic paw tip. Do not claim a new drawing, actual phone test, all modes, or a formal release without the corresponding evidence.
