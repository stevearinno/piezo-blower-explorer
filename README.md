# Piezo Blower Feasibility Explorer

An illustrative web and CLI tool for exploring hypothetical pressure, flow, and battery trade-offs for parallel piezo blower arrays. Built with pure Python 3 and vanilla HTML/CSS/JavaScript with **zero external dependencies**.

> **Disclaimer:** Concept screening only. Inputs are assumptions, not measured blower specifications. This model cannot establish clinical safety or treatment effectiveness.

## Table of contents
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project structure](#project-structure)
- [Bonus features](#bonus-features)
- [Credits](#credits)

## Features

- **Interactive Web Dashboard:** Real-time browser UI for adjusting operating point, single-module specs, parallel module count, and battery assumptions.
- **Pressure–Flow Curve Plot:** Live HTML5 Canvas chart showing the ideal parallel array curve against the requested operating point.
- **Feasibility & Battery Estimates:** Calculates available flow at target pressure, minimum ideal parallel modules, air power, estimated system power, runtime, and required battery capacity.
- **Input Validation:** Validates positive, finite values for pressure, flow, efficiency, battery, and runtime, plus valid module counts and auxiliary power in both the frontend and backend.

## Installation

Through Github:
```bash
git clone https://github.com/stevearinno/piezo-blower-explorer.git
cd piezo-blower-explorer
```

No package installation is required—the project uses only the Python 3 standard library.

## Usage

Ensure you have Python 3 installed (version 3.10 or higher is recommended).

<ol>
<li>

Start the local web server from the project root:

```bash
python3 -m piezo_explorer
```

</li>
<li>

Open your browser and go to:

```text
http://127.0.0.1:8765
```

</li>
<li>

Adjust the assumption fields on the left panel to see updated results, status feedback, and the pressure–flow curve in real time. Click **Reset assumptions** to restore the defaults.

</li>
<li>

Press `Ctrl` + `C` in the terminal to stop the server.

</li>
<li>

**[Optional]** Run in CLI estimation mode (JSON output):

```bash
python3 -m piezo_explorer --estimate --pressure 12 --flow 70 --modules 25
```

</li>
<li>

**[Optional]** Export a standalone single-file HTML dashboard:

```bash
python3 -m piezo_explorer --html dist.html
```

</li>
<li>

**[Optional]** Run the unit tests:

```bash
python3 -m unittest discover -s tests -v
```

</li>
</ol>

## Project structure

```text
.
├── README.md
├── piezo_explorer
│   ├── __init__.py       # Package marker; exports estimate()
│   ├── __main__.py       # Enables `python3 -m piezo_explorer`
│   ├── cli.py            # Argument parsing and CLI entry point
│   ├── model.py          # Pure steady-state estimation logic
│   ├── server.py         # Lightweight HTTP server and standalone HTML bundler
│   ├── template
│   │   └── index.html    # Main HTML markup for the web interface
│   └── static
│       ├── styles.css    # Page layout and dark-theme styling
│       └── app.js        # Form validation, calculations, and canvas charting
└── tests
    └── test_model.py     # Unit tests for model math and edge cases
```

## Bonus features

<ol>
<li>

**Zero Dependencies:** Runs entirely on the Python 3 standard library and vanilla web technologies.

</li>
<li>

**Standalone HTML Bundler:** The `--html` flag inlines CSS and JavaScript into a single portable HTML file for easy sharing.

</li>
<li>

**CLI JSON Output:** The `--estimate` flag lets you script parameter sweeps and inspect numerical results directly from the terminal.

</li>
<li>

**Separated Frontend Assets:** Cleanly splits markup (`template/index.html`), styling (`static/styles.css`), and interactivity (`static/app.js`).

</li>
</ol>

## Credits

Stefanus Wirdatmadja - ``k-swirdat``

Gitea: [stefanuswirdatmadja](https://gitea.kood.tech/stefanuswirdatmadja)

Github: [stevearinno](https://github.com/stevearinno)
