# Product Requirements Document (PRD)
## Smart AI Assistant

### 1. Overview
Smart AI Assistant is a single-page Streamlit web app that lets a user type a question, pick a response "tone," and get an AI-generated answer in that tone using Google's Gemini API.

### 2. Problem Statement
People want quick answers to questions but generic AI answers feel flat. Letting the user pick a tone (funny, strict, motivational, etc.) makes the interaction more engaging and personalized.

### 3. Goals
- Let a user ask any question and get an instant AI-generated answer.
- Let the user choose the "style" the answer is written in.
- Keep the experience to a single screen, no login, no setup.

### 4. Non-Goals
- No user accounts, chat history, or multi-turn conversation.
- No support for file uploads, images, or voice input.
- No mobile app — web only (via Streamlit).

### 5. Target Users
Students, curious users, or anyone wanting quick, casual AI answers — the "Strict Teacher" and "Motivational" tones suggest a study/self-help audience.

### 6. User Stories
| # | As a... | I want to... | So that... |
|---|---------|---------------|------------|
| 1 | User | type a question into a text box | I can ask anything |
| 2 | User | pick a tone from a dropdown | the answer matches the style I want |
| 3 | User | click "Generate" | I get an AI answer on demand |
| 4 | User | see a loading indicator | I know the app is working |
| 5 | User | see a warning if I click Generate with no input | I know I need to type something first |

### 7. Features (v1 — current app)
- Text input box for the question.
- Dropdown to select tone: Normal, Funny, Strict Teacher, Motivational.
- "Generate" button to trigger the AI call.
- Spinner while waiting for response.
- Success message + AI answer displayed on screen.
- Warning message if question is empty.

### 8. Future Ideas (out of scope for now)
- Conversation history within a session.
- More tone options / custom tone input.
- Copy-to-clipboard or download answer button.
- Rate limiting / usage tracking per user.

### 9. Success Metrics
- App loads and responds without errors.
- Answer returned in a few seconds for a typical question.
- User can get a usable answer in under 3 clicks (type, select tone, generate).

### 10. Constraints
- Requires a valid Google Gemini API key (`GOOGLE_API_KEY`) set as an environment variable.
- Single-user, single-session app (Streamlit's default execution model — no persistent backend).