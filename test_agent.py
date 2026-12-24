
from agent import agent

print("\nTesting Saffron Courtyard AI Agent...\n")

result = agent.run_sync(
    "Hello! Please introduce yourself and tell me the restaurant name."
)

print("\nAI RESPONSE:")
print(result.output)
