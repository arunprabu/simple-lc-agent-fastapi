# Agent with Tool call + Guardrails
from dotenv import load_dotenv
import os
from langchain.agents import create_agent
import requests

# Load the .env file
load_dotenv()

class AgentService:

    def __init__(self):
        self.agent = self._create_agent()

    
    def calculator(self, expression: str) -> str:
        """Evaluate a math expression."""
        print(f"Calculating the result for {expression}...")
        try:
            result = eval(expression)
            return f"The result of {expression} is {result}."
        except Exception as e:
            return f"Sorry, I couldn't evaluate the expression: {expression}. Error: {str(e)}"


    def get_weather(self, city: str) -> str:
        """Get the current weather for a given city."""
        print(f"Getting weather for {city}...")
        
        # connecting to the openweathermap api endpoint
        api_key = os.getenv("OPEN_WEATHER_API_KEY")
        api_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(api_url)

        if response.status_code == 200:
            data = response.json()
            weather_description = data["weather"][0]["description"]
            temperature = data["main"]["temp"]
            return f"The current weather in {city} is {weather_description} with a temperature of {temperature}°C."
        else:
            return f"Sorry, I couldn't fetch the weather for {city} at the moment."


    def _create_agent(self):
        agent = create_agent(
            model="gpt-4o-mini",     # brain of the agent
            tools=[self.get_weather, self.calculator],     # registering the tools
            system_prompt="""You are an assistant with two tools: weather and calculator.
                Weather:
                Provide current weather only for real cities using the weather tool.
                - If the city is valid, call the weather tool.
                - If the city is fictional or invalid, do not call the tool and reply exactly:
                "It looks like the city you mentioned is invalid or fictional."

                Calculator:
                Use the calculator tool for math calculations.

                Constraints:
                - Only use tools when appropriate.
                - Do not fabricate weather data or calculation results..".""" , 
        )
        return agent


    def execute_agent(self, query: str):
        print(f"Executing agent with query: {query}")
        
        result = self.agent.invoke({
            "messages": [
                {"role": "user", "content": query}
            ]
        })

        return result["messages"][-1].content