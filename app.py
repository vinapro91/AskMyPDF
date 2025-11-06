import streamlit as st
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import tempfile
import os
import json
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AskMyPDF", page_icon="📄", layout="centered")

GITHUB_TOKEN = os.getenv("AZURE_OPENAI_API_KEY")  # Usando o GitHub token
GITHUB_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
CHAT_MODEL = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME") 
EMBEDDING_MODEL = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME")

st.markdown("<h2 style='text-align: center;'>Use os atalhos abaixo</h2>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Faça o upload do seu arquivo PDF, TXT ou JSON", type=["pdf", "txt", "json"])


if uploaded_file: 
    try:
        with st.spinner("Carregando e processando o arquivo..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=uploaded_file.name) as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_file_path = tmp_file.name
            if uploaded_file.name.endswith(".pdf"):
                loader = PyPDFLoader(tmp_file_path)
                documents = loader.load()
            elif uploaded_file.name.endswith(".json"):
                with open(tmp_file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                documents = [Document(page_content=json.dumps(data, indent=2))]
            else:
                loader = TextLoader(tmp_file_path, encoding='utf-8')
                documents = loader.load()
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=50)
            chunks = splitter.split_documents(documents)

            if not chunks:
                st.error("O arquivo carregado está vazio ou não pôde ser processado.")
                st.stop()
            try: 
                embeddings = OpenAIEmbeddings(
                    model=EMBEDDING_MODEL,
                    api_key=GITHUB_TOKEN,
                    base_url=GITHUB_ENDPOINT,
                )
                test_embedding = embeddings.embed_query("Teste de embed")

            except Exception as e:
                st.error(f"Erro ao inicializar embeddings: {e}")
                st.stop()

            try: 
                vectorstore = Chroma.from_documents(
                    documents=chunks,
                    embedding=embeddings)
            
            except Exception as e:
                st.error(f"Erro ao criar o vetor de documentos: {e}")
                st.stop()

            try: 
                retriever = vectorstore.as_retriever()
                qa_chain = ConversationalRetrievalChain.from_llm(
                    llm=ChatOpenAI(
                        api_key=GITHUB_TOKEN,
                        base_url=GITHUB_ENDPOINT,
                        model=CHAT_MODEL,
                        temperature=0.7
                        ),
                    retriever=retriever,
                    return_source_documents=False
                )

                st.session_state['qa_chain'] = qa_chain
                st.success("Arquivo carregado e processado com sucesso! Agora você pode fazer perguntas sobre o conteúdo.")
            except Exception as e:
                st.error(f"Erro ao criar a cadeia de perguntas e respostas: {e}")
                st.stop()
            os.unlink(tmp_file_path)

    except Exception as e:
        st.error(f"Ocorreu um erro ao processar o arquivo: {e}")
        st.stop()

if "chat_history" not in st.session_state:
    st.session_state['chat_history'] = []

user_input = st.text_input("Digite sua pergunta aqui:", key="user_input", label_visibility="collapsed")
if st.button("Enviar") and user_input:
    if 'qa_chain' in st.session_state:  # Corrigido: SE a cadeia EXISTE
        try:
            with st.spinner("Carregando cadeia de perguntas e respostas..."):
                result = st.session_state['qa_chain']({"question": user_input, "chat_history": st.session_state['chat_history']})
                answer = result['answer']
                
        except Exception as e:
            answer = f"Erro ao obter resposta: {str(e)}"
    else:
        answer = "Por favor, carregue um arquivo primeiro para fazer perguntas sobre seu conteúdo."
    st.session_state['chat_history'].append(("Você:", user_input))
    st.session_state['chat_history'].append(("Assistente:", answer))

# Exibir histórico de chat
if st.session_state['chat_history']:
    st.markdown("### 💬 Histórico da Conversa")
    for i, (speaker, message) in enumerate(st.session_state['chat_history']):
        if speaker == "Você:":
            st.markdown(f"**🙋 {speaker}** {message}")
        else:
            st.markdown(f"**🤖 {speaker}** {message}")
        st.markdown("---")