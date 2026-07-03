# 📧 SmartMail AI – Cold Email Generator (SaaS Style)

SmartMail AI is an AI-powered SaaS-style web application that generates **professional cold emails** for job applications using **Large Language Models (LLMs)** and **vector similarity search**.

It helps users quickly create **formal or friendly emails** tailored to any job description — including **tech, business, and medical roles**.

---

## 🚀 Features

- ✨ AI-generated cold emails
- 🎯 Job-description–based personalization
- 🎨 SaaS-style professional UI (Streamlit)
- 🔄 Tone selection (Formal / Friendly)
- 📥 Download email as a text file
- 🧠 Portfolio-aware generation using ChromaDB
- ☁️ Deployed publicly on Streamlit Cloud

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (Frontend / UI)
- **Groq Cloud API** (LLM Inference)
- **LangChain**
- **ChromaDB** (Vector Database)
- **SentenceTransformers** (Embeddings)

---

## 📂 Project Structure
cold_email_generator/
│
├── app.py # Main Streamlit app
├── prompt.py # Prompt templates
├── init_db.py # Initialize vector database
├── requirements.txt # Python dependencies
├── .env # API keys (not pushed to GitHub)
│
├── utils/
│ └── llm_utils.py # Groq LLM configuration
│
├── portfolio_data/ # Sample portfolio documents
└── chroma_db/ # Vector database (ignored in GitHub)
## 🔐 Environment Variables


---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
⚠️ Never push .env to GitHub

▶️ Run Locally
pip install -r requirements.txt
streamlit run app.py
🌐 Deployment

This app is deployed using Streamlit Community Cloud and can be accessed via a public link for demonstration and evaluation.

👩‍💻 Use Case Examples
Software Engineer job applications
Data / AI roles
Medical & healthcare positions
Business & management roles
Internship and entry-level positions
📌 Author

Developed by Amna Maqsood
Bachelor of Artificial Intelligence (Final Year)

📜 License

This project is for educational and portfolio purposes.