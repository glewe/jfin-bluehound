# Jellyfin Bluehound Theme

I want to create a Jellyfin theme based on CSS only. It shall resemble the `rm-bluehound` design, a cinematic technical spacey look.

## Questions

Assumption: palette, fonts and overall look follow `rm-bluehound` (`Styles.inc` and `bluehound.png`). Correct this if not. Each question has a suggested default.

1. **Which Jellyfin server version do you run?** CSS selectors can differ between versions.
   *Suggested:* target your current version only.

   **Answer:** _12.1_

2. **Which clients and layouts must be supported (desktop browser, mobile, TV)?** Native apps that do not use the web interface ignore custom CSS.
   *Suggested:* desktop browser first, then mobile, TV later.

   **Answer:** _Desktop, browser and mobile_

3. **What is the role of `sample.css`: base to build on, layout reference, or just an example?** If it is the base, which of its behaviours stay? It hides the "Manual Login" and "Forgot Password" buttons, the shuffle button, and the poster, tags and original title on detail pages. Hiding manual login is a problem for users who are not listed on the login screen.
   *Suggested:* layout reference only; start `jfin-bluehound.css` fresh and keep all buttons.

   **Answer:** _It is just a sample theme for reference. If you don't need it, ignore it._

4. **How will the theme be installed: pasted into Dashboard > Custom CSS, or loaded via `@import` from a hosted file?** If hosted, where?
   *Suggested:* hosted on GitHub and loaded via `@import`.

   **Answer:** _When done and pushed, hosted on GitHub and loaded via import. For this developmenet session I will use Dashboard > Custom CSS_

5. **Are external requests for fonts and images acceptable, or must everything be self-hosted?** This concerns Michroma, Saira Semi Condensed and any HUD graphics. `sample.css` also loads `mask.png` from a third-party GitHub repository.
   *Suggested:* keep all assets in our own repository.

   **Answer:** _Download and keep all assets in this repository_

6. **Which pages belong to the first version: home, library, detail, login, video player, dialogs, admin dashboard?**
   *Suggested:* all except the admin dashboard.

   **Answer:** _all except the admin dashboard_

7. **What should the background be: the Bluehound wallpaper, a pure CSS grid/gradient, or Jellyfin's media backdrops with a HUD overlay?**
   *Suggested:* media backdrops with a HUD overlay on detail pages, the wallpaper elsewhere.

   **Answer:** _media backdrops with a HUD overlay on detail pages, the wallpaper elsewhere_

8. **How strong should the HUD effect be: subtle (frames, glow, title bars) or full (also scanlines, sweeps, animations)?** Blur and animation can slow down weaker devices.
   *Suggested:* subtle, with little motion.

   **Answer:** _subtle, with little motion_

9. **Should the accent be cyan everywhere, or should the skin's colour roles carry over (e.g. magenta for music, amber for notices, teal for watched)?**
   *Suggested:* cyan as primary, colour roles only for status and media type.

   **Answer:** _cyan as primary, colour roles only for status and media type_

10. **Do you want decorative HUD labels such as `BH-01 // LIBRARY`?** CSS cannot show live data, so this text is fixed and not translated.
    *Suggested:* a few, on section titles only.

    **Answer:** _a few, on section titles only. but do not use "BH-xxx" just `LIBRARY` for example_

