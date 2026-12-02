"""Physical things as moving points of light: an ocean swell, a flame, a living cell.

``cloud.PointCloud(source="shape")`` makes each shape from fixed random numbers per point and
one animatable ``phase``, so tweening ``phase`` moves every point and nothing else. In the
ocean each point of water rides a small circle (up and forward on the crest, back and down in
the trough), as real water does: the surface travels while no point goes far. The colours are
a ``colormap`` written in place, so they are yours to choose.

Run:  uv run python examples/ocean_cloud.py      (prints what the cloud is)
"""

from phasor import Scene, cloud

s = Scene("ocean_cloud", look="prism")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 3.0)
s.add(cloud.PointCloud(id="sea", source="shape", shape="ocean", count=120_000, size=(6.0, 3.0),
                       scale=1.9, exposure=0.06, point_size=1.2, tilt=0.9,
                       style={"colormap": "#1f6f8b #7fd1c7 #e8fbf5 #12284a"}))  # fmt: skip
s.marker("appear", 0.3)
s.marker("end", 8.0)
s.at("appear").reveal("sea")
s.at("appear").to("sea.phase", 6.0, duration=7.0)  # the swell runs 6 seconds of its life
