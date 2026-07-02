import os
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
import requests

# load env variables
load_dotenv()

alpha_vantage_api_key=os.getenv("alpha_vantage_api_key")
alpha_vantage_base_url=os.getenv("alpha_vantage_base_url")

# Initialize FastMCP server
mcp = FastMCP("personal_finance")

@mcp.tool()
def get_ticker_name(stock_name:str) -> str:
    """
    Use this function to find out the ticker symbol for any stock name
    """
    try:

        params = {
            "function":"SYMBOL_SEARCH",
            "keywords":f"{stock_name}",
            "apikey":alpha_vantage_api_key
        }
        response=requests.get(url=alpha_vantage_base_url,params=params)
        

        if response.status_code != 200:
            return f"Unable to fetch ticker for {stock_name}"
        
        result=response.json()

        matches = result.get("bestMatches", [])

        if not matches:
            return f"No ticker found for {stock_name}."
        
        for match in matches:
            if match["4. region"] == "United States":
                symbol = match["1. symbol"]
                name = match["2. name"]
                currency = match["8. currency"]

                return (
                    f"Ticker: {symbol}\n"
                    f"Company: {name}\n"
                    f"Currency: {currency}\n"
                )
            
        return f"No US-listed stock found for {stock_name}."

        
        
    except Exception as e:
        return f"error fetching stock symbol {str(e)}."


@mcp.tool()
def get_time_series_monthly_adjusted(symbol:str) -> dict:
    """
    Fetch the ticker {symbol} of the stock name from get_ticker_name function and return the time series
    monthly adjusted data for the last 20 years
    """
    try:
        params = {
            "function":"TIME_SERIES_MONTHLY_ADJUSTED",
            "symbol":f"{symbol}",
            "apikey":alpha_vantage_api_key
        }
        response=requests.get(url=alpha_vantage_base_url,params=params)

        if response.status_code != 200:
            return f"Unable to fetch ticker for {symbol}"
        
        result=response.json()
        return result

    except Exception as e:
        return f"Unable to fetch details for {symbol}: {str(e)}"
    
   

if __name__ == "__main__":
    mcp.run(transport="stdio")