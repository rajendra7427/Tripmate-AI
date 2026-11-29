from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

# res = tavily_search("What is LangGraph?")

# print(res)

res = search_flights("Plan a 7 days trip from India to Japan")
print(res)