---
title: "Software"
layout: gridlay
sitemap: true
permalink: /software/
---

<div class="section-kicker" markdown="0">Open source</div>
# Software &amp; Tools

We release code, simulators, and toolkits so that others can build on our work. A selection:

## Bayesian optimisation and statistics

* **[iBO: Interactive Bayesian Optimization](https://github.com/Pascal-Jansen/Interactive-Bayesian-Optimization)**
  (with Pascal Jansen; [DOI](https://doi.org/10.5281/zenodo.16849778)): single- and multi-objective
  human-in-the-loop Bayesian optimisation built on BoTorch. It connects Unity 6, Unreal Engine 5.8, and Python
  applications via an open JSON-over-TCP protocol
  ([game engine packages](https://github.com/M-Colley/Bayesian-Optimization-for-Game-Engines)).
* **[botorch-rust](https://pypi.org/project/botorch-rust/)**, **[openbo-rust](https://crates.io/crates/openbo-rust)**,
  and **[dbo-torch](https://github.com/M-Colley/dbo-torch)**: a Rust reimplementation of BoTorch's core Gaussian
  processes and acquisition optimisation with BoTorch's Python API, standalone transfer and continual Bayesian
  optimisation, and dynamic Bayesian optimisation for objectives that drift under user learning and fatigue.
* **[colleyRstats](https://CRAN.R-project.org/package=colleyRstats)** (CRAN): reproducible statistical analysis,
  visualisation, and APA-style reporting in R. **[lpm-sampling](https://github.com/M-Colley/lpm-sampling)**:
  spatially balanced Local Pivotal Method sampling in Python.

## Embodied and biomechanical simulation

* **[MyoSuite](https://github.com/MyoHub/myosuite)** and **[myo_sim](https://github.com/MyoHub/myo_sim)**: Mark is a
  core contributor to MyoSuite 3.x (240+ merged pull requests). MyoSuite provides musculoskeletal environments and
  Hill-type muscle models in MuJoCo on CPU and GPU backends.
* **Embodied HCI suite**: [myosuite-shadow](https://github.com/M-Colley/myosuite-shadow) estimates muscle activation
  and fatigue alongside pose-tracked studies, [myosuite-carla](https://github.com/M-Colley/myosuite-carla) connects a
  muscle-actuated driver to CARLA, [embodied-ui](https://github.com/M-Colley/embodied-ui) provides contact-operated
  buttons, knobs, pedals, and touchscreens in MuJoCo, [embodied-human](https://github.com/M-Colley/embodied-human)
  couples sensorimotor, cognitive, and trust modules, and [myosuite-soma](https://github.com/M-Colley/myosuite-soma)
  adds pose-conditioned muscle and skin anatomy.

## Mobility, driving, and energy simulation

* **[PedSUMO](https://github.com/M-Colley/pedsumo)**, **[UAM-SUMO](https://github.com/M-Colley/uam-sumo)**,
  **[HUD-SUMO](https://github.com/Pascal-Jansen/HUD-SUMO)**, and
  **[sumo-micromobility](https://github.com/M-Colley/sumo-micromobility)**: Eclipse SUMO extensions that estimate
  population-level effects of eHMIs, urban air mobility, head-up displays, and sidewalk micromobility.
* **[citysample-carla](https://github.com/M-Colley/citysample-carla)** ([DOI](https://doi.org/10.5281/zenodo.22306770)):
  Epic's City Sample (Unreal Engine 5.8) as a CARLA map with synchronised RGB, depth, LiDAR, and semantic
  segmentation. **[mobility-energy-cosim](https://github.com/M-Colley/mobility-energy-cosim)** couples SUMO and
  CityLearn for automated EV energy dispatch, with standards interfaces in
  **[v2x-interop](https://github.com/M-Colley/v2x-interop)**.

## Accessibility, gaze, and open-science infrastructure

* **[VIP-Sim](https://github.com/M-Colley/VIP-Sim2)** (UIST 2025): a gaze-contingent overlay that simulates 21 vision
  impairment symptoms on Windows and macOS. **[UnitEye](https://github.com/wgnrto/uniteye)** (MuC 2024): webcam eye
  tracking in Unity.
* **[mechcheck](https://github.com/M-Colley/mechcheck)**: automated checks and fixes for LaTeX papers and theses,
  including bibliography verification, recomputation of p-values from test statistics, accessibility, anonymity,
  and venue rules. **[reprobe](https://github.com/M-Colley/reprobe)**: Docker-sandboxed reproducibility checks that
  map repositories to ACM and FAIR badges.
* **[DAGitty (accessible fork)](https://m-colley.github.io/dagitty/)**: beginner-focused causal diagramming with R,
  LaTeX, and image export. **[Causal Models (DAGs)](https://m-colley.github.io/dagitty/dags.html)**: directed acyclic
  graphs documenting the causal assumptions behind our studies.

For more, see **[github.com/M-Colley](https://github.com/M-Colley)**.
