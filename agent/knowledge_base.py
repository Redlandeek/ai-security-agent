from datasets import load_dataset
from langchain_core.documents import Document


def build_internal_documents():
    docs = []

    policies = [
        {
            "title": "Password Policy R-2024-001",
            "date": "2024-02-10",
            "content": "Пароль должен содержать минимум 12 символов...",
            "source": "Access Regulation v3.0",
            "type": "policy"
        },
        {
            "title": "2FA Policy IT-2024",
            "date": "2024-01-20",
            "content": "Двухфакторная аутентификация обязательна...",
            "source": "IT Policy v4.1",
            "type": "policy"
        }
    ]

    for p in policies:
        docs.append(
            Document(
                page_content=p["content"],
                metadata=p
            )
        )

    return docs


def load_attackqa(limit=300):
    docs = []

    try:
        dataset = load_dataset("sambanovasystems/attackqa", split="train")

        for i, row in enumerate(dataset):
            if i >= limit:
                break

            docs.append(
                Document(
                    page_content=f"Вопрос: {row['question']}\nОтвет: {row['answer']}",
                    metadata={"source": "AttackQA", "type": "attackqa"}
                )
            )

    except Exception as e:
        print(f"AttackQA error: {e}")

    return docs


def load_megavul(limit=200):
    docs = []

    try:
        dataset = load_dataset("hitoshura25/megavul", split="train")

        for i, row in enumerate(dataset):
            if i >= limit:
                break

            docs.append(
                Document(
                    page_content=f"CVE: {row['cve_id']}\nОписание: {row['cve_description']}",
                    metadata={"source": "MegaVul", "type": "vulnerability"}
                )
            )

    except Exception as e:
        print(f"MegaVul error: {e}")

    return docs