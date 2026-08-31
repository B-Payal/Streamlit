# Low-Level Design (LLD)
## Smart AI Assistant

### 1. File Structure
```
StreamLit/
├── app.py          # Main (and only) application file
├── .env            # Stores GOOGLE_API_KEY (not committed)
└── .gitignore      # Excludes .env from git
```

### 2. Module: app.py

#### 2.1 Imports
```python
import os
from dotenv import load_dotenv
import streamlit as st
from google import genai
```

#### 2.2 Setup / Initialization
| Step | Code | Purpose |
|------|------|---------|
| 1 | `load_dotenv()` | Loads variables from `.env` into environment |
| 2 | `api_key = os.getenv("GOOGLE_API_KEY")` | Reads the Gemini API key |
| 3 | `client = genai.Client(api_key=api_key)` | Creates the Gemini API client |

#### 2.3 UI Elements (in render order)
| Element | Streamlit Call | Details |
|---------|-----------------|---------|
| Title | `st.title("🔥 Smart AI Assistant")` | Page heading |
| Subtitle text | `st.write(...)` | Short description |
| Text input | `st.text_input("Enter your question:")` | Captures `user_input` (string) |
| Tone dropdown | `st.selectbox("Choose response style:", [...])` | Captures `tone`; options: `Normal`, `Funny`, `Strict Teacher`, `Motivational` |
| Generate button | `st.button("Generate")` | Triggers the generation logic below when clicked |

#### 2.4 Core Logic (on "Generate" click)
```python
if st.button("Generate"):
    if user_input:
        prompt = f"Answer this question in a {tone} style: {user_input}"
        with st.spinner("Generating response..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )
        st.success("Response generated!")
        st.write(response.text)
    else:
        st.warning("Please enter a question!")
```

**Logic breakdown:**
1. **Guard clause:** if `user_input` is empty/falsy → show `st.warning` and stop.
2. **Prompt construction:** combine tone + question into a single instruction string.
3. **API call:** `client.models.generate_content()` — synchronous call, wrapped in `st.spinner` for UX feedback during the wait.
4. **Render result:** show `st.success` banner, then `st.write(response.text)` to print the answer.

#### 2.5 Variables
| Variable | Type | Source | Description |
|----------|------|--------|--------------|
| `api_key` | str | env var | Gemini API key |
| `client` | `genai.Client` | SDK init | Client used to call the model |
| `user_input` | str | `st.text_input` | The user's question |
| `tone` | str | `st.selectbox` | Selected style |
| `prompt` | str | constructed | Final instruction sent to Gemini |
| `response` | `GenerateContentResponse` | API call result | Contains `.text` with the answer |

#### 2.6 Error Handling (current state & suggested improvement)
- **Current:** No try/except around the API call — an API failure (bad key, network error, rate limit) will crash the app with a raw traceback.
- **Suggested (simple) fix:**
```python
try:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )
    st.success("Response generated!")
    st.write(response.text)
except Exception as e:
    st.error(f"Something went wrong: {e}")
```

#### 2.7 Configuration
- `.env` file must contain:
  ```
  GOOGLE_API_KEY=your_key_here
  ```
- `.gitignore` already excludes `.env` from version control.

#### 2.8 Sequence (per user click)
1. Streamlit re-runs the whole script top-to-bottom (Streamlit's execution model).
2. Widget values (`user_input`, `tone`) are read from current state.
3. `if st.button("Generate")` evaluates true only on the click that triggered the rerun.
4. Prompt is built → API called → result rendered.
5. Script finishes; app waits for next user interaction.