"""
Multi-Source Knowledge Router

A clean architecture implementation of a multi-agent router system
that classifies queries, routes them to specialized agents in parallel,
and synthesizes results into a combined response.
"""

from src.workflow import build_workflow


def main():
    """Run the multi-agent router workflow."""
    # Build the workflow
    workflow = build_workflow()
    
    print("=" * 60)
    print("Multi-Source Knowledge Router")
    print("=" * 60)
    print("\nDigita 'exit' o 'quit' per uscire\n")
    
    while True:
        # Get user query
        try:
            query = input("🔍 Inserisci la tua domanda: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nArrivederci! 👋")
            break
        
        if not query:
            print("⚠️  La domanda non può essere vuota\n")
            continue
            
        if query.lower() in ['exit', 'quit', 'esci']:
            print("\nArrivederci! 👋")
            break
        
        print("\n" + "⏳ Elaborazione in corso...\n")
        
        # Invoke the workflow
        try:
            result = workflow.invoke({"query": query})
            
            # Display results
            print("=" * 60)
            print(f"📝 Domanda: {result['query']}")
            print("\n🔀 Classificazioni:")
            for c in result["classifications"]:
                print(f"  • {c['source']}: {c['query']}")
            print("\n" + "=" * 60 + "\n")
            print("✨ Risposta Finale:")
            print(result["final_answer"])
            print("\n" + "=" * 60 + "\n")
        except Exception as e:
            print(f"❌ Errore durante l'elaborazione: {e}\n")


if __name__ == "__main__":
    main()
