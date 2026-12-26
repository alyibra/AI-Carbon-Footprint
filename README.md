# AI Carbon Footprint Tracker

A small Flask dashboard that estimates operational carbon emissions for a text prompt using the project's current token-based assumptions. The application tokenizes the prompt, applies a selected model-tier factor and region factor, and displays a low/high estimate, projections, and a comparison chart.

These are assumption-based estimates. The application does not measure energy use, connect to an AI model, or count actual response tokens. Its output range and coefficients have not been experimentally validated by this application.

## Features

- Prompt token count using the `cl100k_base` encoding.
- Three selectable model tiers and three selectable electricity regions.
- Estimated CO2 range and an illustrative car-time equivalent.
- Fixed daily-use projections for 30, 180, 365, and 1,825 days.
- A chart comparing the model-tier estimates for the selected region.

## Technology

- Python and Flask
- `tiktoken` for prompt tokenization
- HTML, CSS, and JavaScript
- Chart.js and Tailwind CSS loaded from public CDNs by the browser

## Project structure

```text
.
├── app/
│   ├── __init__.py
│   ├── constants.py
│   ├── logic.py
│   ├── routes.py
│   ├── static/
│   │   ├── css/styles.css
│   │   └── js/app.js
│   └── templates/index.html
├── tests/
│   └── test_app.py
├── requirements.txt
├── run.py
└── README.md
```

## Prerequisites

- Python 3.9 or newer
- `pip`
- Internet access in the browser for the CDN-hosted Tailwind CSS and Chart.js assets

## Install

From the repository root, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the runtime requirements:

```bash
python -m pip install -r requirements.txt
```

## Run locally

From the repository root, start Flask:

```bash
python run.py
```

Open <http://127.0.0.1:5000/> in a browser. The built-in Flask server is intended for local development, not production deployment.

## API

`POST /api/calculate` accepts JSON:

```json
{
  "prompt_text": "",
  "model": "GPT-4o (Medium)",
  "region": "Germany"
}
```

The supported UI values for `model` are `GPT-4 (Large)`, `GPT-4o (Medium)`, and `GPT-4o mini (Small)`. The UI region values are `West Virginia, USA`, `Germany`, and `Sweden`.

A successful response contains `status`, `tokens`, `co2_range`, `car_range`, `slopes`, and `projections`. The CO2 values and projection values are formatted strings. For example:

```json
{
  "status": "success",
  "tokens": 0,
  "co2_range": "0.0000 - 0.0000 kg",
  "car_range": "0m - 0m",
  "slopes": {
    "GPT-4o mini (Small)": 0.0007154,
    "GPT-4o (Medium)": 0.00160965,
    "GPT-4 (Large)": 0.0028616
  },
  "projections": {
    "mo1": {"co2": "0.00 - 0.00", "car": "0m - 0m"},
    "mo6": {"co2": "0.00 - 0.00", "car": "0m - 0m"},
    "yr1": {"co2": "0.00 - 0.00", "car": "0m - 0m"},
    "yr5": {"co2": "0.00 - 0.00", "car": "0m - 0m"}
  }
}
```

The example illustrates the response shape; exact token count depends on the tokenizer. If fields are omitted, the backend defaults to an empty prompt, `GPT-4o (Medium)`, and Germany.

## Calculation limitations

- Only prompt tokens are counted. Response tokens are not generated or observed.
- The output component is estimated as 3 to 9 times the prompt-side estimate; this is a hardcoded assumption, not a measured output-token energy model.
- Model-tier energy values, regional electricity factors, PUE values, and the car comparison factor are hardcoded without data provenance in the application.
- The projection assumes the same prompt is submitted once per day for each displayed period.
- Training, hardware manufacturing, networking, and end-user device emissions are not modeled.
- The application has no experimental validation or uncertainty quantification. Results should be treated as illustrative estimates, not verified measurements.

See `AI_CARBON_FOOTPRINT_AUDIT.md` for the internal source audit. That file is intentionally ignored by Git and should remain local.

## Tests

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```
