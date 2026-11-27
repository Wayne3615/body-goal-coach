# Body Goal Coach

A personal fitness coach that runs as an installable web app (PWA). It's built for one goal: an aesthetic physique, meaning visible abs, a V-taper (shoulders about 1.6× the waist) and about 10–15% body fat, trained at home with dumbbells and a barbell.

**Live app:** https://wayne3615.github.io/body-goal-coach/

| Pick a day | Workout | Food log | Progress | Goal forecast |
|---|---|---|---|---|
| ![Home](screenshots/home.png) | ![Workout](screenshots/workout.png) | ![Log](screenshots/log.png) | ![Progress](screenshots/progress.png) | ![Forecast](screenshots/progress-2.png) |

<sub>Screenshots use sample data.</sub>

## What it does

- **Setup in 2 minutes.** It asks for age, height, weight and tape measurements, then works out:
  - a daily calorie target (Mifflin-St Jeor BMR × activity, minus 20%)
  - a protein target (1.6–2 g/kg)
  - a step goal that rises each week
  - an estimated body fat (US Navy tape method)
- **Pick a day.** The home screen shows Week N with Day 1 to Day 6 (Push / Pull / Legs, twice) plus an optional Day 7 bonus. It marks today, what's up next and what's already done this week.
- **Guided workout page:**
  - a warm-up checklist, a running workout clock, and the screen stays on (Wake Lock)
  - a looping 3D figure for every exercise, with the working muscles highlighted in red. Turn it with the arrow buttons or by dragging to see it from the side, front or back
  - plain-language instructions: rounds and times, not gym jargon
  - tap-to-complete rounds with a rest timer that beeps and vibrates
  - after each exercise, one question ("did you hit the top number every round?") drives the next session's weight suggestion
  - personal bests are flagged, finished exercises fold away, and a celebration screen summarises the session
- **Equipment-aware.** If you have no bench or pull-up bar, it swaps in alternatives.
- **Easy weeks.** Every 8th week cuts one round from each exercise, so the body can recover.
- **Faster or steady pace.** Faster adds a round to each day's main lift, a short fat-burning finisher (swings, thrusters or mountain climbers), a 25% calorie deficit and a higher step goal.
- **Starting weights.** Every weighted exercise suggests a first weight, then adjusts from what you actually lift.
- **Daily log.** Morning weight, steps, and protein by tapping foods (including Ghanaian staples) or adding your own, plus a weekly tape measure.
- **Food guide.** What to eat most, what to measure and what to cut back on, built around local Ghanaian foods: a plate rule, a high-protein Tom Brown recipe, meal ideas and a sample day.
- **Progress:**
  - a calendar of every session (tap a day to see exercises, rounds and weights)
  - a goal forecast: when abs should show and when the 1.6 ratio is reached, based on your real pace
  - a weight trend with a 7-day average
  - your shoulder-to-waist shape drawn next to the goal shape
  - progress photos with first-vs-latest comparison
  - a weekly check that offers a one-tap ±150 kcal adjustment
- **Private and offline.** Data stays on the device (`localStorage`, photos in IndexedDB), with backup and restore to a JSON file. A service worker caches the app so it works with no signal.

## How it's built

- One self-contained `index.html`: vanilla JavaScript, CSS and inline SVG, with no framework and no build step.
- Exercise animations use a skeleton with two key poses per exercise. Each frame interpolates the joint angles (not positions), so limbs keep their length, then lifts the pose into 3D (left and right limbs, grip and stance width) and projects it at the chosen viewing angle, drawing parts back to front.
- Charts, rings, the calendar and the torso drawings are SVG or HTML, and the layout is mobile-first with light and dark themes.
- `manifest.json` and `sw.js` make it installable and usable offline.

## Install on your phone

- **Android (Chrome):** open the live link, tap ⋮, then *Install app* (or *Add to Home screen*).
- **iPhone (Safari):** open the live link, tap Share, then *Add to Home Screen*.

## Credits

Designed by Steve ([@Wayne3615](https://github.com/Wayne3615)) and built with the help of Claude (Anthropic). This is general fitness guidance, not medical advice.
