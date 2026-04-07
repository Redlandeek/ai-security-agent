# 🔐 AI Security Agent

AI-агент по информационной безопасности с RAG (Retrieval-Augmented Generation).

## 🚀 Возможности

* Анализ политик безопасности
* Ответы по CVE / CWE
* Обработка инцидентов
* Защита от небезопасных запросов
* Семантический поиск (FAISS + embeddings)
* Реранкинг (CrossEncoder)

## 🧠 Архитектура

* LLM: HuggingFace (Zephyr 7B)
* Embeddings: multilingual-e5-base
* Vector DB: FAISS
* Reranker: ms-marco MiniLM
* Датасеты:

  * AttackQA
  * MegaVul

## ⚙️ Установка

```bash
git clone https://github.com/Redlandeek/ai-security-agent.git
cd ai-security-agent

pip install -r requirements.txt
python -m spacy download ru_core_news_sm
```

## ▶️ Запуск

```bash
python main.py
```

## 💬 Примеры запросов

* Как часто менять пароль?
* Что делать при утечке данных?
* Кто имеет доступ к логам?
* Какие есть CVE?

## ⚠️ Ограничения

* Агент отвечает только на основе контекста
* Запрещены вредоносные запросы (exploit, sql injection и др.)

## 📌 TODO

* [ ] Web UI (FastAPI / Streamlit)
* [ ] Docker
* [ ] Подключение SIEM
* [ ] Логи и аудит

