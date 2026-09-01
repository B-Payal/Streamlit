# High-Level Design (HLD)
## Smart AI Assistant

### 1. Architecture Overview
This is a simple, single-tier app: a Streamlit frontend that directly calls the Gemini API. There is no separate backend server or database — Streamlit itself acts as both UI and application logic layer. The app supports two response modes: **plain text** and **structured JSON**.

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
| Streamlit UI | Renders the title, text input, tone dropdown, structured-output checkbox, button, spinner, and output |
| App Logic (app.py) | Builds the prompt, decides response mode (plain text vs structured), calls Gemini API, handles empty-input case |
| Response Schema (`my_schema`) | Defines the fixed JSON shape (`answer`, `key_points`, `difficulty`) used when structured output is enabled |
| google-genai Client | SDK wrapper that sends requests to Gemini and returns responses |
| JSON Parser (`json.loads`) | Converts the structured JSON string returned by Gemini into a Python dictionary for display |
| .env / dotenv | Stores the `GOOGLE_API_KEY` outside source code |
| Gemini API (external) | Generates the AI response — either free-form text or schema-constrained JSON |

### 3. Data Flow

**Common steps (both modes):**
1. User opens the app in a browser → Streamlit renders the page.
2. User types a question, selects a tone, and optionally checks "Structured Output."
3. User clicks "Generate."
4. App builds a prompt string: `"Answer this question in a {tone} style: {question}"`.

**Mode A — Plain Text (checkbox OFF):**
5. App calls `client.models.generate_content(...)` with just the model and prompt.
6. Gemini returns a free-form text response.
7. App displays the response text directly.

**Mode B — Structured Output (checkbox ON):**
5. App calls `client.models.generate_content(...)` with `response_mime_type="application/json"` and a `response_schema` describing the required fields (`answer`, `key_points`, `difficulty`).
6. Gemini returns a JSON string that conforms to the schema.
7. App parses the string with `json.loads()` into a dictionary.
8. App renders each field separately: Answer, Key Points (as a list), and Difficulty.

### 4. Technology Stack
- **Frontend/App framework:** Streamlit (Python)
- **AI Provider:** Google Gemini (`google-genai` SDK), model `gemini-2.5-flash-lite`
- **Output modes:** Free-form text, or schema-constrained JSON via `response_schema` / `response_mime_type="application/json"`
- **Config management:** `python-dotenv` for loading `.env`
- **Language:** Python

### 5. Deployment
- Runs locally via `streamlit run app.py`, or can be deployed to Streamlit Community Cloud / any Python-hosting service.
- Requires `GOOGLE_API_KEY` to be set as an environment variable (via `.env` locally, or secrets manager in production).
- No additional infrastructure needed for structured output — it's handled entirely through API request parameters.

### 6. Key Design Decisions
- **No backend/database:** app is stateless; each interaction is a fresh API call. Keeps the app simple for a single-user demo/utility tool.
- **Single file (app.py):** appropriate given the small scope; no need for multi-module architecture yet.
- **Tone is baked into the prompt text:** simplest way to steer the AI's style without extra API parameters.
- **Structured output is opt-in via checkbox:** keeps the original plain-text behavior fully intact and lets the user choose per-request whether they need machine-readable output.
- **Fixed schema (`answer`, `key_points`, `difficulty`):** a small, predictable shape that's easy to explain and easy to extend later (e.g., adding `sources` or `confidence`).
- **`enum` used for `difficulty`:** constrains Gemini to one of three fixed values instead of free text, making the field reliable to use downstream (e.g., for filtering or sorting).

### 7. Risks / Limitations
- API key exposure if `.env` isn't excluded from version control (currently handled via `.gitignore`).
- No error handling shown for API failures (e.g., invalid key, network issues, rate limits).
- No error handling around `json.loads()` — if Gemini ever returns malformed JSON, the app will crash instead of failing gracefully.
- No caching — every click makes a fresh, billable API call, regardless of mode.
- Structured mode adds a small amount of extra latency/token overhead compared to plain text, since the model must conform to the schema.
