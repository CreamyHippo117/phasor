"""Physical things as moving points of light: an ocean swell (flame and cell are presets too).

``cloud.PointCloud(preset="ocean")`` makes the shape from fixed random numbers per point and
one animatable ``phase``, so tweening ``phase`` moves every point and nothing else. Each point
of water rides a small circle (up and forward on the crest, back and down in the trough), as
real water does: the surface travels while no point goes far. The presets bring palettes that
suit them; a ``colormap`` written in place (``style={"colormap": "#hex #hex ..."}``) replaces
the palette.

Run:  uv run python examples/ocean_cloud.py      (prints what the cloud is)
"""

from phasor import Scene, cloud

s = Scene("ocean_cloud", look="prism")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 3.0)
s.add(cloud.PointCloud(id="sea", preset="ocean", size=(6.0, 3.0)))  # or "flame", "cell"
s.marker("appear", 0.3)
s.marker("end", 8.0)
s.at("appear").reveal("sea")
s.at("appear").to("sea.phase", 6.0, duration=7.0)  # the swell runs 6 seconds of its life
