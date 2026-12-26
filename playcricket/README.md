# Play-Cricket link (test, cricket only)

Not in the real app yet. `cricket.html` is only read, never changed.

- `core.js`: turns an official scorecard into one player's numbers.
- `netlify/functions/playcricket.js`: the small server that holds the club's key.
- `app-part.jsx`, `app-part.css`: the card with Connect and Get my stats.
- `demo.js`: a made-up season for the test version.
- `python3 playcricket/build-test.py OUT_FOLDER`: builds the separate test version.

Never put a real key or player code in this repository. They go in Netlify's settings.
