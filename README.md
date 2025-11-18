## RAG Yoga

A minimal Retrieval-Augmented Generation (RAG) workflow for the Yoga Protocol
Book. The repo lets you extract text from the official PDF, chunk it, embed it
with OpenAI, store the vectors in Chroma, and query the content via a chat
interface.

### Prerequisites

- Python 3.12+
- OpenAI API key with access to `gpt-4o-mini` (or adjust the model)
- Windows PowerShell commands shown below; translate to your shell as needed

### 1. Environment Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
OPENAI_API_KEY=sk-your-key
```

### 2. Prepare the Source Text

1. Ensure the PDF `Yoga Protocol Book.pdf` is located in the project root.
2. Extract plain text:
   ```powershell
   python src/pdf_To_Text.py
   ```
   This generates `yoga_text.md`. Move or copy it into `data/yoga_text.md`
   (the scripts expect the file there).

### 3. Build the Vector Database

```powershell
python src/create_db.py
```

This script:

- loads `data/yoga_text.md`
- splits it into overlapping chunks
- embeds with `OpenAIEmbeddings`
- persists a Chroma database to the `db/` directory

### 4. Ask Questions

After the DB exists, run:

```powershell
python src/ask.py
```

You will be prompted for a question, and the script will retrieve the most
relevant chunks before sending them to GPT for an answer.

### Troubleshooting

- **Import errors**: Re-run `pip install -r requirements.txt` within the venv.
- **Missing `data/yoga_text.md`**: Make sure the file exists at
  `data/yoga_text.md`; adjust the path in `split_text.py` only if you relocate
  the data.
- **Missing `OPENAI_API_KEY`**: Confirm the `.env` file is present and that you
  restarted your shell after creating it.
