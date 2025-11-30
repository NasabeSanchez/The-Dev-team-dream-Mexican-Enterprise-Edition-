import time
from src.orchestration.orquestador import Orquestador
from src.agents.agente_beto import AgenteBeto
from src.agents.agente_laura import AgenteLaura

def main():
    print("\n🏢 --- WELCOME TO 'THE DEV OFFICE' v1.0 (Godínez Edition) --- 🏢")
    print("Licenciado Godínez is checking his emails...")
    time.sleep(1) # Dramatic pause
    print("Ready. El Jefe is waiting for your requests. (Type 'salir' to escape).")
    
    # 1. We instantiate each agent from their own class
    beto = AgenteBeto()
    laura = AgenteLaura()

    # 2. We create a dictionary with the agents that the orchestrator will use
    equipo = {
        "beto": beto,
        "laura": laura
    }
    
    # 3. We inject the team into the Orchestrator when creating it
    jefe = Orquestador(agentes=equipo)
    
    while True:
        try:
            user_input = input("\n👤 You: ")
            if user_input.lower() in ['salir', 'exit', 'bye']:
                print("\nJEFE: Get to work! I mean... See you later! Remember to fill your timesheet.")
                break
            
            print("\n... 📨 Sending ticket to management ...\n")
            
            # The Boss receives the request and routes it
            full_result = jefe.enrutar_peticion(user_input)
            
            # --- The Drama unfolds (with a real-time effect) ---
            print("="*50)
            print("👀  INTERNAL CHISME (DECISION LOG)  👀")
            print("="*50)
            
            for log_entry in full_result['discusion']:
                time.sleep(1.5) 
                print(f"👉 {log_entry}")
                
            print("\n" + "="*50)
            print("🚀  FINAL DELIVERABLE  🚀")
            print("="*50)
            time.sleep(1)
            print(full_result['producto_final'])
            
        except KeyboardInterrupt:
            print("\n\nJEFE: Leaving without notice? That's going on your annual review.")
            break
        except Exception as e:
            print(f"\n🔥 BOMBERAZO (System Error): {e}")

if __name__ == "__main__":
    main()