# Mahalaxmi Ambulance and Funeral Services website

Static website for Delhi NCR: home, 11 service pages (each with its own section on the home page), 33 hospital-area pages, about, contact, sitemap.

## Files
- `data.py` - phone numbers, services text, FAQs, areas (edit this most)
- `extra.py` - longer service details, "keep ready" lists, steps
- `illustrations.py` - vector graphics and icons for every service
- `build.py` - page layouts and SEO
- `assets/style.css`, `assets/script.js` - design and booking form

## Build
```
python build.py
```
The finished site is created in `docs/`. Commit and push `docs/`.

## Use your own real photos
Put a photo named after the service in `assets/img/`, for example `assets/img/icu-ambulance.jpg`
(landscape, about 1120 x 760 pixels, under 200 KB; jpg, webp or png). Run `python build.py`.
Service names: icu-ambulance, ventilator-ambulance, cardiac-ambulance, stroke-emergency-ambulance,
critical-patient-transport, oxygen-supported-patient-transport, home-freezer-box, mobile-mortuary-van,
funeral-services, dead-body-transport, outstation-ambulance.
Photos replace the illustration on cards, home sections and service pages.

## Publish free on GitHub Pages
1. Push this folder to a GitHub repository.
2. Settings > Pages > Deploy from a branch > `main` > folder `/docs`.
3. Set `SITE_URL` in `data.py` to your live address, run `python build.py`, push again.
4. Add `SITE_URL/sitemap.xml` in Google Search Console and create a Google Business Profile.
