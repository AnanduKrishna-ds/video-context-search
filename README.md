# VideoMind — Multimodal Video Context Search Engine

Ask anything about any video in plain English. Get accurate answers with exact timestamps.

![VideoMind](https://img.shields.io/badge/Python-3.10-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green) ![Whisper](https://img.shields.io/badge/Whisper-OpenAI-orange) ![FAISS](https://img.shields.io/badge/FAISS-Meta-red)

---

## What It Does

VideoMind is a multimodal RAG (Retrieval Augmented Generation) system that lets users search through video content using natural language. It understands both what is **said** (audio) and what is **shown** (visuals), making search far more powerful than simple subtitle search.

Upload a local video or paste a YouTube URL. Ask a question. Get a plain English answer with clickable timestamps that jump the video to the exact moment.

---

## Demo Queries

- *"What is the general saying about a bell?"* → Explains the Navy SEAL brass bell tradition with timestamps at 3:48, 3:52, 3:57
- *"Describe the stage scene"* → Returns visual descriptions from BLIP alongside transcript segments
- *"What is the theme of this song?"* → Semantic search across lyrics and visual captions
- *"In which part does the person say his name?"* → Pinpoints the exact timestamp

---

## Architecture

```
Video Input (local file or YouTube URL)
        │
        ▼
┌─────────────────────────────────────────────────┐
│                  INGESTION PIPELINE              │
│                                                  │
│  Whisper ──────► Transcript Segments             │
│                         │                        │
│  OpenCV ──► Scene  ──► BLIP ──► Frame Captions   │
│             Filter                    │          │
│                                       ▼          │
│                              Aligner (merge by   │
│                               timestamp)         │
└─────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────┐
│                  SEARCH PIPELINE                 │
│                                                  │
│  Sentence Transformers ──► Embeddings            │
│                                  │               │
│                              FAISS Index         │
└─────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────┐
│                  QUERY PIPELINE                  │
│                                                  │
│  User Query ──► Embed ──► FAISS Search           │
│                                  │               │
│                           Top-K Segments         │
│                                  │               │
│                          Groq LLM Summary        │
└─────────────────────────────────────────────────┘
        │
        ▼
  Answer + Timestamps
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend API | FastAPI |
| Audio Transcription | OpenAI Whisper (local) |
| Frame Extraction | OpenCV |
| Scene Filtering | Pixel difference (cv2.absdiff) |
| Frame Captioning | BLIP (Salesforce/blip-image-captioning-base) |
| Text Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Store | FAISS |
| LLM Summarization | Groq (llama-3.3-70b-versatile) |
| YouTube Download | yt-dlp |
| Frontend | HTML / CSS / JavaScript |

---

## Project Structure

```
video-context-search/
├── api/
│   ├── main.py              # FastAPI app entry point
│   └── routes.py            # All API endpoints
├── ingestion/
│   ├── transcriber.py       # Whisper audio transcription
│   ├── frame_extractor.py   # OpenCV frame extraction (every 2s)
│   ├── scene_filter.py      # Remove duplicate/similar frames
│   ├── frame_captioner.py   # BLIP visual captioning
│   └── aligner.py           # Merge captions with transcript by timestamp
├── search/
│   ├── embedder.py          # Sentence Transformer embeddings
│   ├── vector_store.py      # FAISS store and search
│   └── retriever.py         # Query embedding and retrieval
├── summarizer/
│   └── groq_client.py       # Groq LLM answer generation
├── ingestion/
│   └── youtube_loader.py    # yt-dlp YouTube downloader
├── frontend/
│   └── index.html           # Full frontend (video player + chat)
├── models/
│   └── blip/                # Local BLIP model files
├── .env                     # API keys
└── requirements.txt
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/video-context-search.git
cd video-context-search
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn openai-whisper sentence-transformers faiss-cpu groq python-dotenv yt-dlp opencv-python==4.8.1.78 numpy==1.26.4 Pillow transformers
```

### 4. Download BLIP model

Download the following files from [Salesforce/blip-image-captioning-base](https://huggingface.co/Salesforce/blip-image-captioning-base/tree/main) and place them in `models/blip/`:

- `pytorch_model.bin` (~990MB)
- `config.json`
- `preprocessor_config.json`
- `tokenizer_config.json`
- `tokenizer.json`
- `vocab.txt`
- `special_tokens_map.json`

### 5. Set up environment variables

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free Groq API key at [console.groq.com](https://console.groq.com)

---

## Running the App

### Start the backend

```bash
uvicorn api.main:app --reload
```

Backend runs at `http://127.0.0.1:8000`

### Open the frontend

Open `frontend/index.html` directly in your browser from File Explorer.

> Do not use Live Server — it will auto-refresh during processing and interrupt the pipeline.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload` | Upload a local video file |
| POST | `/upload-url` | Process a YouTube URL |
| GET | `/search?user_querry=...` | Search the processed video |
| GET | `/video/{filename}` | Stream a processed video |
| GET | `/` | Health check |
| GET | `/docs` | Swagger UI |

---

## How It Works

### Upload Pipeline
1. **Whisper** transcribes the video audio into timestamped segments
2. **OpenCV** extracts one frame every 2 seconds
3. **Scene Filter** removes visually similar consecutive frames using pixel difference
4. **BLIP** generates a text description for each remaining frame
5. **Aligner** merges frame captions into transcript segments by matching timestamps
6. **Sentence Transformers** embeds the combined text (transcript + captions)
7. **FAISS** stores all embeddings in a searchable vector index

### Search Pipeline
1. User query is embedded using the same Sentence Transformer model
2. FAISS finds the top-5 most semantically similar segments
3. Groq LLM generates a plain English answer from those segments
4. Exact timestamps are returned as clickable chips in the UI

---

## Notes

- Processing time on CPU is roughly 3-4 minutes per minute of video
- BLIP model requires ~990MB disk space (downloaded once, cached locally)
- Groq API free tier is sufficient for normal usage
- YouTube downloads are limited to formats supported by yt-dlp without a JavaScript runtime

---

## Future Improvements

- GPU support for faster Whisper and BLIP inference
- Multi-video search across a library
- Clip extraction — return a short video clip instead of just a timestamp
- Speaker diarization — identify who is speaking at each moment
- Support for Zoom recordings and other meeting platforms
