# Jellyfin Bluehound Theme

A cinematic, technical, space-style theme for [Jellyfin](https://jellyfin.org), made with CSS only and based on the `rm-bluehound` Rainmeter skin.

## Features

- Cyan HUD look with subtle frames, glow and very little motion: an occasional background scan and header glint, both off when the device asks for reduced motion
- Bluehound wallpaper in Full HD and 4K, with media backdrops and a HUD overlay on detail pages
- Fonts and images are served with the theme, with no other third-party sources
- Covers the home, library, detail, login and video player pages, and dialogs (not the admin dashboard)

## Requirements

- Jellyfin **12.1**. Other versions are not targeted and may look wrong in places.
- The Jellyfin web interface, on desktop or mobile. Native apps that do not use the web interface ignore custom CSS.

## Installation

1. In Jellyfin, open **Dashboard → Branding** (**General** on some versions).
2. Paste this line into **Custom CSS code**:

   ```css
   /* @import url("https://cdn.jsdelivr.net/gh/glewe/jfin-bluehound@main/jfin-bluehound.css"); */
   @import url("https://cdn.jsdelivr.net/gh/glewe/jfin-bluehound@7756936/jfin-bluehound.css");
   ```

3. Save, then reload the page with **Ctrl+F5**.

To try the theme on one device only, paste the same line into **Settings → Display → Custom CSS code** instead.

To remove the theme, delete the line and save.

> Do not use the `raw.githubusercontent.com` address of the stylesheet. GitHub serves it as plain text, and browsers generally refuse to apply it.

## Updates

The line above follows the latest version on the `main` branch. Because the files are cached, a change can take a while to appear:

- jsDelivr can serve the previous version for about 12 hours.
- Your browser can keep the previous version for up to 7 days.

To get an update sooner:

1. Open <https://purge.jsdelivr.net/gh/glewe/jfin-bluehound@main/jfin-bluehound.css> to clear the jsDelivr copy of the stylesheet.
2. Reload Jellyfin with **Ctrl+F5**.

To stay on a fixed version, replace `@main` in the address with a release tag or commit hash.

## Fonts

[Michroma](assets/fonts/OFL-Michroma.txt) and [Saira Semi Condensed](assets/fonts/OFL-SairaSemiCondensed.txt) are included under the SIL Open Font License.

