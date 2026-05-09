from ingest import ingest
from query import answer_question

PDF_PATH = "data/gen_ai_app_development_with_databases_whitepaper.pdf"


def main():
    pdf_path = PDF_PATH
    print(f"Ingesting {pdf_path} ...")
    ingest(pdf_path)

    print("\nReady. Type your questions (Ctrl+C to quit).\n")
    while True:
        try:
            query = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not query:
            continue

        answer = answer_question(query)
        print(f"Assistant: {answer}\n")


if __name__ == "__main__":
    main()
