def build_prompt(scenario):
    """
    Converts a DisasterScenario object into
    a natural language prompt for an LLM.
    """

    prompt = f"""
You are an expert traffic management assistant helping authorities
during a natural disaster.

Disaster Information:
- Disaster Type: {scenario.disaster_type}
- Affected Zone: {scenario.affected_zone}
- Blocked Roads: {", ".join(scenario.blocked_roads)}
- Emergency Level: {scenario.emergency_level}

Tasks:
1. Suggest safe alternative traffic routes.
2. Identify roads that should be prioritized for emergency vehicles.
3. Recommend immediate traffic control actions.

Respond with clear, practical, and actionable advice.
"""

    return prompt
