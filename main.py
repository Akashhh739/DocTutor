import os
import sys
from src.tutor_engine import TutorEngine

def main():
    print("Initializing AI PDF Teacher...")
    try:
        engine = TutorEngine()
    except Exception as e:
        print(f"Error initializing engine: {e}")
        return
        
    while True:
        print("\n" + "="*40)
        print(" AI PDF Teacher Main Menu ".center(40, '='))
        print("="*40)
        print("1. Ingest learning material (PDF)")
        print("2. Start tutoring session")
        print("3. Exit/Quit")
        
        choice = input("\nSelect an option (1-3): ").strip()
        
        if choice == '1':
            data_dir = "data"
            os.makedirs(data_dir, exist_ok=True)
            pdf_files = [f for f in os.listdir(data_dir) if f.endswith('.pdf')]
            
            if not pdf_files:
                print(f"\n[!] Please place a PDF file inside the '{os.path.abspath(data_dir)}' directory first.")
                continue
                
            filename = pdf_files[0]
            if len(pdf_files) > 1:
                print("\nAvailable PDFs:")
                for i, f in enumerate(pdf_files):
                    print(f"  {i+1}. {f}")
                
                try:
                    pdf_idx = int(input("\nSelect a PDF number: ")) - 1
                    if 0 <= pdf_idx < len(pdf_files):
                        filename = pdf_files[pdf_idx]
                    else:
                        print("[!] Invalid selection.")
                        continue
                except ValueError:
                    print("[!] Invalid input.")
                    continue
                    
            engine.ingest_document(filename)
            
        elif choice == '2':
            # Interactive loop
            session_active = True
            while session_active:
                session_active = engine.start_tutoring_session()
                if session_active:
                    cont = input("\nWould you like another question? (y/n): ")
                    if cont.lower() != 'y':
                        break
                        
        elif choice == '3':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("[!] Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
