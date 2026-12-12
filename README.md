# Road Rakshak

**Smarter Roads. Safer Journeys. Faster Emergency Response.**

Road Rakshak is an India-focused, modular road-safety and intelligent traffic-management platform. It connects roadside computer vision, road-hazard mapping, driver monitoring, warning-only retrofit ADAS, predictive risk analytics and emergency-response coordination through one common event platform.

> **Status:** Early-stage MVP scaffold. The event API and documentation are provided as a development starter. Vision models, phone capture, embedded firmware, production dashboards and government integrations are planned—not yet implemented or certified.

## Five connected modules

1. **Roadside AI and road-condition monitoring** — candidate helmet/triple-riding/wrong-way detection, evidence packaging, pothole and hazard reporting.
2. **Driver monitoring and sobriety controls** — local fatigue/distraction warnings; future alcohol interlock using a calibrated breath instrument.
3. **Affordable retrofit ADAS** — warning-only forward-collision, pedestrian/animal and blind-spot alerts for heterogeneous Indian traffic.
4. **Predictive road-risk intelligence** — candidate high-risk road segments and time windows from validated crash, traffic, road and weather data.
5. **Emergency response** — crash/SOS detection, offline delivery and future authorised ambulance route/signal-priority coordination.

## Architecture at a glance

```mermaid
flowchart TB
  subgraph EDGE["Roadside and vehicle edge"]
    CCTV["CCTV / NVR"]
    PHONE["Phone / dashcam"]
    VEH["DMS / IMU / GNSS / SOS"]
    ADAS["Retrofit ADAS"]
  end
  subgraph PLATFORM["Road Rakshak platform"]
    GATE["MQTT / HTTPS gateway"]
    QUEUE["Durable event queue"]
    API["FastAPI event services"]
    DB[("PostgreSQL + PostGIS target")]
    OBJ[("Evidence object storage")]
    ML["Risk analytics / model registry"]
    GATE --> QUEUE --> API
    API --> DB
    API --> OBJ
    DB --> ML
  end
  subgraph OPS["Authorised operations"]
    POLICE["Traffic-police review"]
    ROAD["Municipal / NHAI maintenance"]
    ERSS["State emergency dispatch"]
    ATCS["Traffic-control centre"]
  end
  CCTV --> GATE
  PHONE --> GATE
  VEH --> GATE
  ADAS --> GATE
  API --> POLICE
  API --> ROAD
  API --> ERSS
  ML --> ATCS
```

See [Architecture](docs/ARCHITECTURE.md), [AI and Data](docs/AI_AND_DATA.md), [Hardware and BOM](docs/HARDWARE_AND_BOM.md), [MVP Roadmap](docs/MVP_ROADMAP.md), and [Safety and Integration](docs/SAFETY_AND_INTEGRATION.md).

## Quick start

Requirements: Python 3.11+.

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

```bash
curl http://127.0.0.1:8000/healthz
curl -X POST http://127.0.0.1:8000/api/v1/events \
  -H "Content-Type: application/json" \
  -d @../contracts/sample-crash-event.json
curl http://127.0.0.1:8000/api/v1/events
pytest -q
```

The starter uses local SQLite for development. It does not yet provide authentication, encryption, agency integration, production evidence storage or high-availability guarantees.

## Repository structure

```text
road-rakshak/
├── docs/                         # architecture, AI, hardware, roadmap, safety
├── contracts/                    # common event schema and example
├── backend/                      # FastAPI API and tests
├── firmware/esp32-crash-node/    # embedded prototype notes
├── dashboard/                    # frontend implementation plan
├── docker-compose.yml
└── .github/workflows/ci.yml
```

## Non-negotiable safety rules

- AI creates a **candidate**; authorised human review is required before enforcement.
- Do not infer legal speed from uncalibrated pixel movement.
- No public-signal wiring or green-light command from a DIY device.
- No engine shutdown while a vehicle is moving.
- MQ-3 is for bench demonstration only, not a legal breathalyser.
- DMS and ADAS warnings must run locally; cloud loss must not disable them.
- Retain identifiable video only with an approved purpose, access control and retention policy.
- Label model outputs as uncertain and report results by camera, time, weather and road type.

## First milestone

Recorded CCTV clip → violation candidate → common event API → human-review dashboard. Then add phone pothole reports and an ESP32 bench SOS node. Keep eChallan, ERSS-112 and signal priority behind mock adapters until written authority approval.

## References

- [India Driving Dataset — IIIT Hyderabad](https://idd.insaan.iiit.ac.in/)
- [MHA Emergency Response Support System — 112](https://www.mha.gov.in/emergency-response-support-system-erss)
- [MoRTH](https://morth.nic.in/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [PostgreSQL](https://www.postgresql.org/) / [PostGIS](https://postgis.net/)
- [SUMO traffic simulation](https://sumo.dlr.de/docs/)
- [MeitY](https://www.meity.gov.in/)

**Project name:** Road Rakshak  
**GitHub repository:** `anmol20prince30-lgtm/road-rashak`
