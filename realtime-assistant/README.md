# Real-Time Information Assistant

## Description

This project is a simple AI assistant that retrieves
weather and currency information using public APIs.

It uses LangChain to connect the APIs to an AI model.

## APIs

1. Open-Meteo: Retrieves current weather.
2. Frankfurter: Retrieves currency exchange rates.

Both APIs can be used without API keys.

## LangChain Tools

### get_weather
Gets the current weather for a city.

### convert_currency
Converts an amount between two currencies.

The AI chooses which tool to use based on the question.

## Setup

Create a virtual environment:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

Install packages:

    python -m pip install -r requirements.txt

Create the environment file:

    cp .env.example .env

Add your OpenAI API key to the .env file.

## Run

    python main.py

Type exit to stop.

## Example Questions

- What is the weather in Doha?
- What is the weather in London?
- Convert 100 USD to EUR.
- Convert 50 EUR to USD.
- Convert 200 QAR to USD.

## Error Handling

The program handles:
- Empty questions
- Invalid cities
- Invalid currencies
- API timeouts
- Unavailable API services

## Limitations and Risks

- Weather and exchange rates can change.
- Public APIs may become unavailable.
- Exchange rates may differ from bank rates.
- The AI may select the wrong tool.
- The AI may explain API results incorrectly.
- OpenAI API usage may cost money.
- API keys should never be uploaded to GitHub.