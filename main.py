import os
from ingester import Ingester
from retriever import Retriever
from generator import Generator


def main():
    print("\n" + "="*50)
    print("     DOCUMENT Q&A SYSTEM")
    print("="*50 + "\n")

    ingester = Ingester()
    retriever = Retriever()
    generator = Generator()

    while True:
        print("\nWhat would you like to do?")
        print("1. Ingest a PDF")
        print("2. Ask a question")
        print("3. Quit")

        choice = input("\nEnter 1, 2 or 3: ").strip()

        if choice == "1":
            pdf_path = input("Enter PDF path: ").strip()
            if not os.path.exists(pdf_path):
                print("File not found. Please check the path.")
                continue
            ingester.ingest(pdf_path)

        elif choice == "2":
            query = input("\nYour question: ").strip()
            if not query:
                continue

            print("\nSearching documents...")
            chunks = retriever.retrieve(query)

            if not chunks:
                print("No relevant chunks found.")
                continue

            print(f"Found {len(chunks)} relevant chunks. Generating answer...\n")
            answer = generator.generate(query, chunks)

            print("="*50)
            print("ANSWER:")
            print("="*50)
            print(answer)

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()