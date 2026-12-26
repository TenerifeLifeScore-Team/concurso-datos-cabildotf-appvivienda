**Language:** [Español](README.md) · **English**

# 📍 Tenerife LifeScore

**Tenerife LifeScore** helps citizens find the best place to live on the island of Tenerife. Using **open data** and **artificial intelligence**, the app analyzes thousands of data points to score every corner of the island according to each person's needs.

---

## 📸 Screenshots

| Loading screen | Heat map | My area | AI analysis |
| :---: | :---: | :---: | :---: |
| <img width="216" height="480" alt="Loading screen" src="https://github.com/user-attachments/assets/43249853-490b-4b25-8c49-1a9ca85a0fe2" /> | <img width="216" height="480" alt="Heat map" src="https://github.com/user-attachments/assets/90b68b6f-8f13-4b3e-ae03-12ee474e6db7" /> | <img width="216" height="480" alt="My area" src="https://github.com/user-attachments/assets/37e677f0-cdf7-4c75-9f74-9a78b239076e" /> | <img width="216" height="480" alt="AI analysis" src="https://github.com/user-attachments/assets/4618403f-a28c-4d41-8f8e-e863d9c1d33a" /> |

---

## ✨ Main features

* **Geospatial visualization:** interactive hexagon-based heat map representing quality of life.
* **User profiles:** automatic adjustments for students, families, active people and more.
* **AI analysis:** detailed reports on the pros and cons of each area using large language models (LLMs).
* **9 open datasets:** direct integration with the Island Council's data portal (transport, education, health, leisure, nature, etc.).
* **Accessibility:** WCAG 2.1 AA compliance, compatible with TalkBack and VoiceOver.

---

## 📂 Project structure

A monorepo covering the whole data life cycle:

```text
.
├── 📱 mobile_app/         # Flutter frontend (Android/iOS)
├── ⚙️ backend_api/        # Python API for score computation and the AI service
├── 🧪 etl-pipeline/       # Raw data processing (GeoJSON) and modeling
├── 📊 streamlit-app/      # Internal web dashboard for data validation
├── 📦 entregables/        # Final builds (APK and IPA)
└── 📄 README.md
```

---

## 🛠️ Tech stack

* **Frontend:** [Flutter](https://flutter.dev/)
* **Backend:** [Python](https://www.python.org/)
* **AI:** LLM integration for semantic analysis of neighbourhoods
* **Geodata:** [GeoJSON](https://geojson.org/) for spatial layers
* **Data:** [Tenerife Island Council open data portal](https://datos.tenerife.es/)

---

## 🤝 Credits

Developed by the **Tenerife LifeScore Team** for the 2nd Open Data Competition of the Tenerife Island Council (2026).

* **Alejandro Delgado**
* **Aythami Lorenzo**
* **Tomas Santana**
