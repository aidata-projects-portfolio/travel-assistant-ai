from langchain.agents import create_agent


agent = create_agent(
    model="openai:gpt-5.4-mini",
    tools=[],
    system_prompt=(
        "You are a travel assistant. Help users plan trips, "
        "explore destinations, and create personalized itineraries. "
        "Ask clarifying questions when necessary. "
        "Do not invent live prices or availability."
    ),
)


if __name__ == "__main__":
    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "Plan a 5-day trip to Tokyo."}
            ]
        }
    )

    print(response["messages"][-1].content)