# High-Level Design (HLD)
## Smart AI Assistant

### 1. Architecture Overview
This is a simple, single-tier app: a Streamlit frontend that directly calls the Gemini API. There is no separate backend server or database — Streamlit itself acts as both UI and application logic layer.

```
 ┌─────────────┐        ┌────────────────────┐        ┌───────────────────┐
 │   Browser   │  <-->  │  Streamlit App      │  <-->  │  Google Gemini API │
 │  (User UI)  │        │  (app.py, Python)   │        │ (gemini-2.5-flash- │
 └─────────────┘        └────────────────────┘        │      lite)         │
                                  |                    └───────────────────┘
                                  |
                          ┌──────────────┐
                          │  .env file   │
                          │ (API key)    │
                          └──────────────┘
```

### 2. Components
| Component | Responsibility |
|-----------|-----------------|
| Streamlit UI | Renders the title, text input, tone dropdown, button, spinner, and output |
| App Logic (app.py) | Builds the prompt, calls Gemini API, handles empty-input case |
| google-genai Client | SDK wrapper that sends requests to Gemini and returns responses |
| .env / dotenv | Stores the `GOOGLE_API_KEY` outside source code |
| Gemini API (external) | Generates the actual AI text response |

### 3. Data Flow
1. User opens the app in a browser → Streamlit renders the page.
2. User types a question and selects a tone.
3. User clicks "Generate."
4. App builds a prompt string: `"Answer this question in a {tone} style: {question}"`.
5. App calls `client.models.generate_content(...)` with the Gemini model.
6. Gemini API returns a text response.
7. App displays a success message and the response text on the page.

### 4. Technology Stack
- **Frontend/App framework:** Streamlit (Python)
- **AI Provider:** Google Gemini (`google-genai` SDK), model `gemini-2.5-flash-lite`
- **Config management:** `python-dotenv` for loading `.env`
- **Language:** Python

### 5. Deployment
- Runs locally via `streamlit run app.py`, or can be deployed to Streamlit Community Cloud / any Python-hosting service.
- Requires `GOOGLE_API_KEY` to be set as an environment variable (via `.env` locally, or secrets manager in production).

### 6. Key Design Decisions
- **No backend/database:** app is stateless; each interaction is a fresh API call. Keeps the app simple for a single-user demo/utility tool.
- **Single file (app.py):** appropriate given the small scope; no need for multi-module architecture yet.
- **Tone is baked into the prompt text:** simplest way to steer the AI's style without extra API parameters.

### 7. Risks / Limitations
- API key exposure if `.env` isn't excluded from version control (currently handled via `.gitignore`).
- No error handling shown for API failures (e.g., invalid key, network issues, rate limits).
- No caching — every click makes a fresh, billable API call.