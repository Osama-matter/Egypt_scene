"""Shared state of the scene. Modules read and change these values."""

time_of_day = 7.0      # 0..24 hours
time_speed = 0.01      # hours added every frame
paused = False
brightness = 1.0       # 0.45 at night .. 1.0 at noon (computed in sky.py)

boat_x = 300.0
boat_dir = 1           # 1 = moving right, -1 = moving left
boat_speed = 0.8

caravan_x = -100.0
walk_phase = 0.0       # drives the camel legs

wave_phase = 0.0       # drives waves, boat bobbing, sail, palms, sun rays
cloud_offset = 0.0
show_help = True
