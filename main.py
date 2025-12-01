from tools import IoTSensorTool, WeatherAPITool
from agents import OrchestratorAgent

def main():
    print("=== AADI: Agent-based Agricultural Decision Intelligence ===")
    
    # Initialize Tools
    iot_tool = IoTSensorTool()
    weather_tool = WeatherAPITool()
    
    # Initialize the Meta-Learning Orchestrator
    aadi_system = OrchestratorAgent()
    
    # Run the Agentic Workflow
    result = aadi_system.run_workflow(
        soil_tool=iot_tool,
        weather_tool=weather_tool,
        farm_id="FARM_101",
        crop_type="Wheat"
    )
    
    # Output the result
    print("\n" + "="*40)
    print("FINAL AGENT OUTPUT")
    print("="*40)
    print(result)
    print("="*40)

if __name__ == "__main__":
    main()