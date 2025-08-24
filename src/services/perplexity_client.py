"""
Perplexity API client for real-time financial data
"""
import httpx
from typing import Optional

from config.settings import settings


class PerplexityClient:
    """Client for interacting with Perplexity API"""
    
    def __init__(self):
        self.api_key = settings.perplexity_api_key
        self.base_url = "https://api.perplexity.ai"
        self.model = "llama-3.1-sonar-small-128k-online"
        
    async def get_financial_data(self, query: str) -> str:
        """Get real-time financial data from Perplexity"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": "You are a financial data assistant. Provide current, accurate financial information with specific data points."
                            },
                            {
                                "role": "user", 
                                "content": f"Provide current financial information related to: {query}"
                            }
                        ],
                        "max_tokens": 500,
                        "temperature": 0.1
                    },
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result["choices"][0]["message"]["content"]
                else:
                    print(f"Perplexity API error: {response.status_code}")
                    return ""
                    
        except Exception as e:
            print(f"Error calling Perplexity API: {e}")
            return ""
