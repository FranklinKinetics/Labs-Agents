# Code (v0, first run)

Working scripts from the G3 Pasqua run, kept as run. Not yet tidied into the skill.
- `pull.py`: pulls Sentinel-2 (Earth Search) and Sentinel-1 RTC (Planetary Computer) for a 3.2 km box; drops cloudy optical passes using the SCL band.
- `count.py`: the hand-traced loop centreline and the 330 m elevator exclusion; radar score A (per-spot baseline).
- `count3.py`: radar score B (field-relative, per-orbit baseline).
- `optcount.py`: optical score (darkening against passes within 30 days).

Needs: Python 3, rasterio, pystac-client, planetary-computer, numpy, scipy, pillow. Intermediate files (`pasqua_stack.npz`, `s1db.npy`) aren't committed; `pull.py` rebuilds them in about two minutes.
