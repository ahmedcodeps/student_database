# Test Evidence

## Test 1: Weather

**Question:** What is the weather in Doha?

**Expected response:** The assistant uses the weather tool and returns the current temperature, humidity, and wind speed in Doha.

## Test 2: Weather

**Question:** What is the weather in London?

**Expected response:** The assistant uses the weather tool and returns the current weather conditions in London.

## Test 3: Currency

**Question:** Convert 100 USD to EUR.

**Expected response:** The assistant uses the currency tool and returns the current EUR equivalent of 100 USD and the exchange rate date.

## Test 4: Currency

**Question:** How much is 50 EUR in USD?

**Expected response:** The assistant uses the currency tool and returns the current USD equivalent of 50 EUR.

## Test 5: Currency

**Question:** Convert 200 QAR to USD.

**Expected response:** The assistant uses the currency tool and returns the current USD equivalent of 200 QAR.

## Error Test 1: Invalid location

**Input:** A city that cannot be found.

**Expected result:** City not found.

## Error Test 2: Invalid currency

**Input:** Convert 100 ABC to USD.

**Expected result:** The currency API returns an error for the unsupported currency.

## Error Test 3: Empty question

**Input:** An empty message.

**Expected result:** Please enter a question.

## Testing Summary

The assistant is designed to use two external APIs through LangChain tools. The examples above describe expected behavior and are not verified live API results.