# Multi-Agent Router Architectures

Esempio di architettura Multi Agentica con Layer di Routing seguendo i principi del Clean Code.

## 📋 Prerequisiti

- Python 3.12+
- Poetry
- OpenAI API Key

## 🚀 Setup

1. **Clona il repository** (o usa il progetto esistente)

2. **Installa le dipendenze**:
   ```bash
   poetry install
   ```

3. **Configura le variabili d'ambiente**:
   
   Copia il file template e personalizzalo:
   ```bash
   cp .env.template .env
   ```
   
   Modifica il file `.env` e inserisci la tua chiave API OpenAI:
   ```env
   OPENAI_API_KEY=sk-your-real-api-key-here
   ```

4. **Esegui l'applicazione**:
   ```bash
   poetry run python main.py
   ```

## 🎮 Come Usare l'Applicazione

### Avvio in Modalità Interattiva

Lancia l'applicazione con:

```bash
poetry run python main.py
```

L'applicazione si avvierà in modalità interattiva dove puoi inserire le tue domande direttamente dal terminale.

### Esempi di Domande

#### 🔍 Domande che interrogano un singolo agente:

**GitHub** (codice, issue, PR):
- "Come è implementata l'autenticazione nel codice?"
- "Ci sono issue aperte sulla sicurezza API?"
- "Quali PR hanno modificato il sistema di autenticazione?"

**Notion** (documentazione interna):
- "Qual è la procedura interna per l'autenticazione?"
- "Dove trovo la documentazione sull'API?"
- "Ci sono policy per la gestione dei token?"

**Slack** (discussioni del team):
- "Cosa dicono i colleghi sull'autenticazione?"
- "Ci sono discussioni recenti sui token?"
- "Quali best practice usa il team?"

#### 🌐 Domande cross-source (interrogano più agenti in parallelo):

- "How do I authenticate API requests?"
- "Come gestisco il refresh dei token?"
- "Qual è il processo completo di autenticazione dalla docs al codice?"
- "Dove trovo informazioni su OAuth2 nel progetto?"
- "Come implemento l'API key rotation?"
- "Quali sono le best practices per JWT tokens?"

### Uscire dall'Applicazione

Digita `exit`, `quit` o `esci` per terminare, oppure premi `Ctrl+C`.

## 📁 Struttura del Progetto

```
multi-agent-router-architectures/
├── src/
│   ├── models/          # Data models e stati
│   ├── tools/           # Tools per GitHub, Notion, Slack
│   ├── agents/          # Factory pattern per gli agent
│   ├── nodes/           # Nodi del workflow
│   ├── workflow/        # Costruzione del grafo LangGraph
│   └── config/          # Configurazioni e prompts
├── .env                 # Variabili d'ambiente (NON committare!)
├── .env.template        # Template per le variabili d'ambiente
├── main.py              # Entry point dell'applicazione
└── pyproject.toml       # Dipendenze Poetry
```

## 🔧 Configurazione

Tutte le configurazioni sensibili sono nel file `.env`:

- `OPENAI_API_KEY`: Chiave API OpenAI (obbligatoria)
- `AGENT_MODEL`: Modello per gli agenti specializzati (default: `openai:gpt-4o`)
- `ROUTER_MODEL`: Modello per routing e sintesi (default: `openai:gpt-4o-mini`)

Consulta [.env.template](.env.template) per la documentazione completa.

## 🏗️ Architettura

Il sistema implementa un pattern di routing multi-agente:

1. **Classifier**: Analizza la query e determina quali agenti invocare
2. **Agents**: Agenti specializzati (GitHub, Notion, Slack) eseguiti in parallelo
3. **Synthesizer**: Combina i risultati in una risposta coerente

## 📝 Licenza

MIT
