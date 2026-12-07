# Munich City Center SUMO Scenario

[![smoke test](https://github.com/TUMFTM/munich-sumo-scenario/actions/workflows/smoke-test.yml/badge.svg)](https://github.com/TUMFTM/munich-sumo-scenario/actions/workflows/smoke-test.yml)
[![SUMO 1.26.0](https://img.shields.io/badge/Eclipse%20SUMO-1.26.0-blue)](https://eclipse.dev/sumo/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)

A calibrated microscopic traffic simulation of the Munich city center for [Eclipse SUMO](https://eclipse.dev/sumo/), covering a typical weekday morning (06:00–12:00).
The demand was synthesized from inductive loop detector counts and floating car data, as described in our ITSC 2026 paper ([citation](#citation)).

![Study area with road network and inductive loop detector coverage](study_area_detector_locations.png)

| | |
|---|---|
| Network | 11.5 km², 309 km of roads, 164 signalized intersections (from OpenStreetMap, refined by hand) |
| Demand | 200,046 cars and delivery vans, typical Tuesday–Thursday morning |
| Calibration | R² = 0.986 and median GEH < 0.5 against measured counts on 293 road segments (15-minute intervals) |
| Tested with | Eclipse SUMO 1.26.0 |

## Quick start

```bash
pip install eclipse-sumo==1.26.0   # or install SUMO from https://sumo.dlr.de/docs/Downloads.php
git clone https://github.com/TUMFTM/munich-sumo-scenario.git
cd munich-sumo-scenario
sumo-gui -c munich_scenario.sumocfg
```

A full headless run (`sumo -c munich_scenario.sumocfg`) takes about 15 minutes.
The simulation runs from 05:50 to 12:00 (SUMO time 21000–43200).

To record edge flows, trip data and statistics in `output/`, use the run script (Python 3.9+; extra options are passed to SUMO):

```bash
python run_scenario.py               # full run
python run_scenario.py --end 22800   # first 30 minutes
```

## Repository structure

```text
munich_scenario.sumocfg        SUMO configuration
network/                       road network and display polygons
demand/                        routes (gzipped, read directly by SUMO) and vehicle types
gui/                           sumo-gui view settings
run_scenario.py                run with standard outputs
```

## Limitations

Only motorized traffic (cars and delivery vans) is simulated; pedestrians, bicycles and public transport are not.
The calibration scores measure agreement with the counts the demand was fitted to, not predictions at roads without detectors.

## Citation

The paper has been accepted at ITSC 2026 and is not yet published. Please cite:

```bibtex
@inproceedings{mutter2026demand,
  author    = {Mutter, Joshua Alban and Schuhmann, Fabian and Lienkamp, Markus},
  title     = {Data-Driven Microscopic Traffic Demand Synthesis: Fusing Sparse Stationary Sensors and Floating Car Data},
  booktitle = {2026 IEEE 29th International Conference on Intelligent Transportation Systems (ITSC)},
  year      = {2026},
  note      = {Accepted, to appear}
}
```

## License

[Apache License 2.0](LICENSE).
The network and polygons are derived from [OpenStreetMap](https://www.openstreetmap.org/copyright) data © OpenStreetMap contributors (ODbL).
