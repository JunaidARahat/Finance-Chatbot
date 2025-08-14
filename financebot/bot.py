import os
from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_astradb import AstraDBVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

load_dotenv()

class FinanceBot:
    def __init__(self, data_dir="data"):
        self.data_path = os.path.join(data_dir, "finance-data.pdf")
        self.embedding = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))
        self.vstore = self._initialize_vector_store()
        self.chain = self._create_generation_chain()

    def _load_and_split_pdf(self):
        loader = PyPDFLoader(self.data_path)
        pages = loader.load()

        raw_text = ''
        for i, doc in enumerate(pages):
            text = doc.page_content
            if text:
                raw_text += text

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100,
        )

        docs = text_splitter.split_text(raw_text)
        # To be compatible with AstraDBVectorStore.add_documents, we need to convert strings to Documents
        from langchain_core.documents import Document
        return [Document(page_content=text) for text in docs]

    def _initialize_vector_store(self):
        vstore = AstraDBVectorStore(
            embedding=self.embedding,
            collection_name="financebot",
            api_endpoint=os.getenv("ASTRA_DB_API_ENDPOINT"),
            token=os.getenv("ASTRA_DB_APPLICATION_TOKEN"),
            namespace=os.getenv("ASTRA_DB_KEYSPACE"),
        )
        # Ingest data if the collection is empty. This is a simple check.
        # A more robust check might be needed in a production environment.
        if vstore.collection.count_documents() == 0:
            docs = self._load_and_split_pdf()
            vstore.add_documents(docs)
        return vstore

    def _create_generation_chain(self):
        retriever = self.vstore.as_retriever(search_kwargs={"k": 3})

        PRODUCT_BOT_TEMPLATE = """
        Your finance bot is an expert in finance related advice.
        Ensure your answers are relevant to the query context and refrain from straying off-topic.
        Your responses should be concise and informative.

        CONTEXT:
        {context}

        QUESTION: {question}

        YOUR ANSWER:
        """

        prompt = ChatPromptTemplate.from_template(PRODUCT_BOT_TEMPLATE)
        llm = ChatOpenAI()

        chain = (
            {"context": retriever, "question": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )
        return chain

    def get_response(self, query):
        return self.chain.invoke(query)
