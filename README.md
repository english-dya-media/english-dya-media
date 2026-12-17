# GeoWorks studio

Pipeline for the daily schematic Shorts of **GeoWorks** (geotechnical software and soil-mechanics lessons by
Salar Khaiiatali), posted on the GeoWorks LinkedIn Page through Metricool.

- `RUNBOOK.md` – the format, the accuracy rules and the daily run. Start here.
- `BACKLOG.md` – topics still to make, in order. `episodes.json` – what has been made and scheduled.
- `studio/` – the code: `lib/` (drawing, voice, timing, render, verify, upload) and `episodes/NN_slug/`.

This branch (`geoworks-studio`) is separate from `main`, which belongs to another project. Rendered videos are
uploaded to the `geoworks-media` branch, which holds only the latest one.
