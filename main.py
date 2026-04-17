from models.llm_engine import LLMEngine

from models.prompt_builder import build_prompt

from data.scenario import DisasterScenario



def test_scenario():
    scenario = DisasterScenario(
        disaster_type= "flood",
        affected_zone="Zone-A",
        blocked_roads=["Roads-2","Roads-5"],
        emergency_level= "High"
    )

    print("Scenario Created:")
    print("Disaster:",scenario.disaster_type)
    print("Zone:",scenario.affected_zone)
    print("Blocked roads:",scenario.blocked_roads)
    print("Emergency level:",scenario.emergency_level) 

    prompt = build_prompt(scenario)

    print("\nGenerated LLM Prompt:")
    print(prompt)
    llm = LLMEngine()
    ai_response = llm.generate_decision(prompt)

    print("\nAI Traffic Management Recommendation:")
    print(ai_response)


def main():
    print("Disaster traffic LLM system starting") 
    test_scenario()



if __name__ == "__main__":   # (__name__ )this is a built in variable in python
    main()
 
