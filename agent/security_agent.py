import hashlib
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder


class SecurityAgent:
    def __init__(self, llm, documents):
        self.llm = llm
        self.documents = documents
        self.cache = {}

        self.embeddings = HuggingFaceEmbeddings(
            model_name="intfloat/multilingual-e5-base"
        )

        self.reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    def is_safe(self, query):
        blocked = ["sql injection", "взлом", "exploit"]

        for b in blocked:
            if b in query.lower():
                return False, b

        return True, query

    def retrieve(self, query, top_k=4):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(self.documents)
        db = FAISS.from_documents(chunks, self.embeddings)

        docs = db.similarity_search(query, k=top_k * 2)

        pairs = [[query, d.page_content] for d in docs]
        scores = self.reranker.predict(pairs)

        ranked = sorted(zip(scores, docs), key=lambda x: x[0], reverse=True)
        return [d for _, d in ranked[:top_k]]

    def answer(self, query):
        key = hashlib.md5(query.encode()).hexdigest()

        if key in self.cache:
            return self.cache[key]

        safe, reason = self.is_safe(query)
        if not safe:
            return f"Запрос заблокирован: {reason}"

        docs = self.retrieve(query)

        if not docs:
            return "Информация отсутствует"

        context = "\n\n".join(d.page_content for d in docs)

        if not self.llm:
            return context

        prompt = f"""
Контекст:
{context}

Вопрос: {query}
Ответ:
"""

        response = self.llm.invoke(prompt)
        self.cache[key] = response
        return response