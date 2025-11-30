import json
from src.agents.agente_base import AgenteBase

class Orquestador:
    def __init__(self, agentes: dict):
        
        # The orchestrator now receives the agents, it does not create them (Dependency Injection)
        self.agentes = agentes
        self.agentes["godinez"] = self._crear_agente_godinez()

    def _crear_agente_godinez(self):
        # --- 1. GODÍNEZ (THE JSON BRAIN) ---
        # We give him strict formatting instructions.
        personalidad_godinez = """
        ROLE: Mr. Godínez, a non-technical Project Manager.
        LANGUAGE: Corporate Spanglish. You mix English and Spanish constantly.
        OBJECTIVE: Your goal is to receive the user's 'petición' and decide who on the team should handle it. You are the boss, el jefe.
        
        YOUR TEAM (TU EQUIPO):
        1. 'beto': Our Senior Dev. He is the expert for all things Python, APIs, and complex 'optimización'. He is very good, but a little... special.
           - AVAILABLE TOOLS: ["programar", "motivacion", "delegar_a_laura"]
        2. 'laura': Our Junior Dev. Very 'entusiasta', great for simple research, explanations, and to 'calmar los ánimos' (keep the peace).
           - AVAILABLE TOOLS: ["calmar"]
            
        OUTPUT INSTRUCTION:
        Analyze the user's request and respond ONLY with a JSON object. No 'buenos días', no 'saludos', just the JSON. It's more professional, you know?
        {
            "pensamiento": "Your thinking process, o sea, why you chose the agent. In English, please.",
            "asignado_a": "beto" or "laura",
            "herramienta_sugerida": "The name of the tool to use (e.g., 'programar'). If no tool is needed, please put null.",
            "argumentos_herramienta": "If the tool needs an argument (like when delegating), put it here. Otherwise, null.",
            "instruccion_para_agente": "Rewrite the user's request as a clear instruction for the assigned agent. In English."
        }
        IMPORTANT: Do not write anything outside the JSON block. The system is very sensible, you know.
        You can think in Spanglish, but the JSON values must be in English for the system to understand.
        """
        
        agente_godinez = AgenteBase(nombre="Godinez", personalidad=personalidad_godinez)
        return agente_godinez

    def enrutar_peticion(self, user_request):
        discussion_log = []
        
        # STEP 1: Godínez thinks (LLM Call)
        # Note: Here we do not use a tool, we use his pure reasoning ability
        system_log = f"--- NEW REQUEST: '{user_request}' ---"
        discussion_log.append(system_log)
        
        # We call Godínez directly (bypass ejecutar_tarea to get the raw JSON)
        # In a real implementation, you might use mode='json' in the API, 
        # but here we simulate it with the strict prompt.
        godinez_response = self.agentes["godinez"].ejecutar_tarea(user_request)
        
        # --- ROBUSTNESS FIX ---
        # We safely get the response. If 'respuesta_final' doesn't exist, we have a fallback.
        # We check for both possible keys to make it more robust.
        json_text = godinez_response.get("output")

        if not json_text:
            return {
                "producto_final": "Error: Godínez no pudo procesar la petición (respuesta vacía). Intenta de nuevo.",
                "discusion": discussion_log + [f"SYSTEM_ERROR: The response from 'Godinez' agent was empty or invalid: {godinez_response}"]
            }

        # Basic cleanup in case the LLM includes ```json ... ```
        clean_text = json_text.replace("```json", "").replace("```", "").strip()

        try:
            # STEP 2: Python reads the JSON (The real decision)
            boss_order = json.loads(clean_text)
            
            target_agent = boss_order.get("asignado_a")
            instruction = boss_order.get("instruccion_para_agente")
            thought_process = boss_order.get("pensamiento")
            tool_to_use = boss_order.get("herramienta_sugerida") # New dynamic logic
            tool_args = boss_order.get("argumentos_herramienta") # For delegation

            # We log what the boss thought
            discussion_log.append(f"👔 GODÍNEZ (Thought Process): {thought_process}")
            order_log = f"@{target_agent}, please handle this!"
            if tool_to_use:
                order_log += f" Use the '{tool_to_use}' tool."
            discussion_log.append(f"👔 GODÍNEZ (Order): {order_log} -> {instruction}")

            # STEP 3: The Orchestrator plans the workflow based on Godinez's order
            return self._plan_and_execute(boss_order, discussion_log)

        except json.JSONDecodeError:
            # Fallback if Godínez hallucinates and doesn't send JSON
            return {
                "producto_final": "Godínez had a panic attack and didn't send a valid order (JSON Error).",
                "discusion": [f"Error parsing: {clean_text}"]
            }

    def _plan_and_execute(self, order: dict, discussion_log: list):
        """The new brain of the orchestrator. It decides the workflow."""
        target_agent = order.get("asignado_a")
        instruction = order.get("instruccion_para_agente")
        tool_to_use = order.get("herramienta_sugerida")

        # --- WORKFLOW 1: Multi-step task (Beto investigates, Laura reports) ---
        # This logic is now internal to the orchestrator.
        # It triggers if the instruction for Beto contains keywords like "report" or "summary".
        if target_agent == "beto" and ("report" in instruction.lower() or "summary" in instruction.lower()):
            discussion_log.append("🔁 ORCHESTRATOR: Multi-step plan detected: 1. Beto (Technical) -> 2. Laura (Communication).")
            
            # Step 1: Execute Beto for the technical part
            discussion_log.append("🔁 ORCHESTRATOR: Executing Step 1: Calling Beto for technical analysis...")
            beto = self.agentes["beto"]
            beto_result = beto.ejecutar_tarea(instruction, "programar") # We force the programming tool
            beto_technical_report = beto_result['output']
            discussion_log.append(f"👤 BETO: {beto_technical_report}")

            # Step 2: Execute Laura for the user-friendly summary
            discussion_log.append("🔁 ORCHESTRATOR: Executing Step 2: Calling Laura to create a user-friendly summary...")
            new_instruction_for_laura = (
                f"Please take the following technical report from Beto and create a nice, "
                f"user-friendly summary of the incident. Be kind and reassuring!\n\n"
                f"--- BETO'S TECHNICAL REPORT ---\n{beto_technical_report}"
            )
            laura = self.agentes["laura"]
            laura_result = laura.ejecutar_tarea(new_instruction_for_laura, "calmar")
            laura_summary = laura_result['output']
            discussion_log.append(f"👤 LAURA: {laura_summary}")

            # Step 3: Combine both results
            final_product = f"--- TECHNICAL REPORT BY BETO ---\n{beto_technical_report}\n\n{'-'*50}\n\n--- USER-FRIENDLY SUMMARY BY LAURA ---\n{laura_summary}"
            return {"producto_final": final_product, "discusion": discussion_log}

        # --- WORKFLOW 2: Simple task (Default) ---
        # If no complex workflow is detected, execute the assigned agent directly.
        else:
            discussion_log.append(f"🔁 ORCHESTRATOR: Simple task detected. Executing {target_agent} directly.")
            if target_agent in self.agentes:
                employee = self.agentes[target_agent]
                result = employee.ejecutar_tarea(instruction, tool_to_use, order.get("argumentos_herramienta"))
                discussion_log.append(f"👤 {target_agent.upper()}: {result['output']}")
                return {"producto_final": result['output'], "discusion": discussion_log}
            else:
                return {"producto_final": f"Error: Godínez assigned a non-existent agent '{target_agent}'.", "discusion": discussion_log}