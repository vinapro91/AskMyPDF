# AskMyPDF

A powerful document Q&A application that allows you to chat with your PDF, TXT, and JSON files using AI. Built with Streamlit and LangChain, powered by GitHub Models API.

## 🚀 Features

- **Multi-format Support**: Upload and query PDF, TXT, and JSON files
- **Intelligent Chat**: Ask questions about your document content in natural language
- **Conversation History**: Keep track of your Q&A sessions
- **Real-time Processing**: Fast document processing and embedding generation
- **GitHub Models Integration**: Powered by GitHub's AI models for high-quality responses

## 🛠️ Technologies Used

- **Frontend**: Streamlit
- **AI Framework**: LangChain
- **Language Model**: GPT-4o via GitHub Models API
- **Embeddings**: OpenAI Text Embedding 3 Small
- **Vector Store**: Chroma
- **Document Processing**: PyPDF, TextLoader, JSON support

## 📋 Requirements

- Python 3.8+
- GitHub Models API access token
- Required Python packages (see `requirements.txt`)

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/vinapro91/AskMyPDF.git
   cd AskMyPDF
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory with:
   ```env
   AZURE_OPENAI_API_KEY=your_github_models_api_token
   AZURE_OPENAI_ENDPOINT=https://models.github.ai/inference
   AZURE_OPENAI_VERSION=2024-06-30-preview
   AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o
   AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME=openai/text-embedding-3-small
   ```

## 🚀 Usage

1. **Start the application**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Upload a document**:
   - Click "Browse files" or drag and drop your PDF, TXT, or JSON file
   - Wait for the document to be processed

4. **Start chatting**:
   - Type your questions in the input field
   - Click "Enviar" (Send) to get AI-powered answers
   - View your conversation history below

## 📝 Supported File Types

- **PDF**: Extract and query text content from PDF documents
- **TXT**: Process plain text files
- **JSON**: Parse and query structured JSON data

## 🔑 Getting GitHub Models API Access

1. Visit [GitHub Models](https://github.com/marketplace/models)
2. Sign up for access to GitHub Models
3. Generate an API token
4. Add the token to your `.env` file

## 📊 How It Works

1. **Document Upload**: Files are temporarily stored and processed
2. **Text Extraction**: Content is extracted based on file type
3. **Text Chunking**: Documents are split into manageable chunks
4. **Embedding Generation**: Text chunks are converted to vector embeddings
5. **Vector Storage**: Embeddings are stored in Chroma vector database
6. **Query Processing**: User questions are embedded and matched with relevant document chunks
7. **AI Response**: GPT-4o generates contextual answers based on retrieved content

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Support

If you encounter any issues or have questions, please [open an issue](https://github.com/vinapro91/AskMyPDF/issues) on GitHub.

## 🌟 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web app framework
- [LangChain](https://langchain.com/) for the powerful AI orchestration
- [GitHub Models](https://github.com/marketplace/models) for providing AI model access
- [Chroma](https://www.trychroma.com/) for vector storage capabilities