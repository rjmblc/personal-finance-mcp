This is a MCP server which connects to external api's such as currency rates, stocks & news to build personal finance advisor application driven by LLM,crewai,MCP server.

# Fetch ticker name for a stock
use the https://www.alphavantage.co/query?function=SYMBOL_SEARCH&keywords={stock_name}&apikey=demo endpoint to fetch the ticker symbol for the stock name. eg: {stock_name} = Tesla
and save the stock symbol

# Fetch TIME_SERIES_MONTHLY_ADJUSTED details for the stock
use the https://www.alphavantage.co/query?function=TIME_SERIES_MONTHLY_ADJUSTED&symbol=0R0X.LON&apikey=demo endpoint to get the time series monthly adjusted details for the stock symbol retrieved from the previous request

# Fetch latest news for the stock

# Fetch latest currency exchange of usd to inr
