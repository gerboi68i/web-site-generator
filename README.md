# Static Site Generator (Python)

A small, dependency-free Python generator that produces responsive, single-file
business websites from data. Each business is described as a dictionary (brand,
colour palette, services, contact details) and the generator renders a complete,
self-contained HTML page with string.Template. Adding a new site is a few lines of
data instead of hand-written markup.

## Files
- gen_service.py - generic local-service template (palette-driven, optional phone/email/Facebook)
- gen_auto.py - auto-repair shop template
- gen_fb.py - salon and restaurant template

## Run
python3 gen_service.py

Writes one index.html per business entry. Pairs with the Netlify deploy client to publish each result.
