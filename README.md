# Local AI - Private, Voice-Enabled Chatbot on Mac

Running AI without the cloud: a hands-on project building a fully offline, voice-enabled chatbot using open-source LLMs. Private by design, fast by default.

## What I'm Building

A browser-based AI assistant that accepts **voice and text input**, streams responses, and remembers conversation history - all running locally on a Mac. No API keys, no subscriptions, no data leaving the machine.

## Tech Stack

| Layer             | Tool                              |
|-------------------|-----------------------------------|
| LLM runtime       | Ollama                            |
| LLMs              | Gemma 3, Llama 3.2, Qwen, Mistral |
| Speech-to-text    | MLX Whisper (Apple Silicon)       |
| Web UI            | Streamlit                         |
| Language          | Python 3.13                       |

## About This Project

I'm working through **_Build Applications with Local AI Models on a Mac_** by Keiji Kamigusa (Manning Publications) - a hands-on guide to building a private, voice-enabled AI assistant that runs entirely on a Mac. 

Everything in `Notes/` and `Code/` is my own writing and implementation: chapter summaries in my words, scripts I wrote myself following the concepts. This repo tracks my progress and serves as a proof of the skills along the way. 

## Roadmap

Based on my progress through the book, roughly in order:

-[X]     Terminal basics, Homebrew, Ollama setup

-[]     First local LLM converstaion (Gemma 3 4B)

-[]     Python virtual environments + Ollama Python API

-[]     Streaming CLI chatbot

-[]     Streamlit web UI

-[]     Voice input: mic capture + MLX Whisper transcription

-[]     Full voice-enabled chat app

-[]     Session state, chat history, and context management

-[]     Model comparison + custom MOdelfile personalities

-[]     RAG with ChromaDB

## Repo Layout

├──Notes/           Chapter notes and takeaways

├──Code/            Scripts and apps, organized by milestone

└──Models/          Local model storage (weights not tracked in Git)

Model weights live outside Git on purpose; they're gigabytes of binary.
See download instructions below. 

## Setup

Requirements: Mac (Applie Silicon ideal), macOS Ventura+, 16 GB RAM recommended.

    bash
git clone https://github.com/mwilliams-us/local_ai.git

cd local_ai

# Install Ollama (if needed)
brew install ollama

ollama serve            # in one terminal

ollama pull gemma3:4b   # in another

# Python environment
python3 -m venv .venv

source .venv/bin/activate

pip install ollama streamlit

