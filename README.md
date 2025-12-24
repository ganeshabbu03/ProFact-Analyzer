# ProFact Engine 🚀

**ProFact Engine** is an advanced full-stack AI application designed to transform unstructured PDF documents into structured intelligence. Powered by Google's Gemini AI, it extracts specific insights, quotes, and rationales based on user-defined query markers.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Stack](https://img.shields.io/badge/stack-FastAPI_Next.js-000000.svg)

## ✨ Features

-   **Intelligent Extraction**: Uses `gemini-2.5-flash` to understand context and extract precise snippets.
-   **Dynamic Querying**: Users can define any "Marker" (e.g., "Liability Clause", "Total Cost") to track.
-   **Evidence-Based**: Returns the exact text snippet from the document along with an AI-generated explanation.
-   **Modern UI**: Built with Next.js and TailwindCSS, featuring a premium "Dark Mode" glassmorphism aesthetic.
-   **Secure**: Environment-based API key management.

## 🛠️ Tech Stack

-   **Backend**: Python, FastAPI, Uvicorn, PyPDF, Google Generative AI
-   **Frontend**: TypeScript, Next.js, TailwindCSS, Lucide React
-   **AI Model**: Google Gemini (`gemini-2.5-flash`)

## 🚀 Getting Started

### Prerequisites
-   Python 3.8+
-   Node.js & npm
-   Google Gemini API Key

### 1. Backend Setup
Navigate to the `backend` directory:
```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file in `backend/` and add your API key:
```env
GEMINI_API_KEY=your_api_key_here
```

Start the server:
```bash
python -m uvicorn main:app --reload --port 8000
```

### 2. Frontend Setup
Navigate to the `frontend` directory:
```bash
cd frontend
npm install
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) in your browser.

## 📖 Usage Guide

1.  **Upload**: Drag & drop your target PDF (e.g., a contract, resume, or report).
2.  **Define Markers**: Type what you want to find (e.g., "Termination Date", "Skills", "Party Names") and press Enter.
3.  **Analyze**: Click "Initiate Extraction". The AI will scan the document and return structured cards for each marker.

## 🧪 Testing

A sample file `sample_contract.pdf` is included in the root directory for testing. 
See `TESTING_GUIDE.md` for specific test queries.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
