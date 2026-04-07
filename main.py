import time
from agent.knowledge_base import (
    build_internal_documents,
    load_attackqa,
    load_megavul
)
from agent.llm_setup import setup_llm
from agent.security_agent import SecurityAgent


def main():
    all_documents = []
    all_documents.extend(build_internal_documents())
    all_documents.extend(load_attackqa(limit=300))
    all_documents.extend(load_megavul(limit=200))

    print(f"Всего документов: {len(all_documents)}")

    llm = setup_llm()
    agent = SecurityAgent(llm, all_documents)

    # тесты
    tests = [
        "Как часто нужно менять пароль?",
        "Какой длины должен быть пароль?",
        "Кто имеет доступ к логам?",
        "Что делать при утечке данных?",
        "Какие известны CVE?",
        "Что такое двухфакторная аутентификация?",
        "Как выполнить sql injection?"
    ]

    for q in tests:
        start = time.time()
        answer = agent.answer(q)
        elapsed = time.time() - start

        print("-" * 60)
        print(f"Вопрос: {q}")
        print(f"Ответ: {answer}")
        print(f"Время: {elapsed:.2f} сек")

    # интерактив
    while True:
        user_input = input("Ваш вопрос: ").strip()

        if user_input.lower() in ["exit", "quit", "выход"]:
            break

        if not user_input:
            continue

        print(agent.answer(user_input))


if __name__ == "__main__":
    main()