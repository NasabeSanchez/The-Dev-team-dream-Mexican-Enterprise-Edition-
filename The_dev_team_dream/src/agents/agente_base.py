import google.generativeai as genai
from config import config

class AgenteBase:
    def __init__(self, nombre, personalidad, herramientas=None, modelo="gemini-2.5-pro"): #the option to choose model
        self.nombre = nombre
        self.api_key = config.GOOGLE_API_KEY
        genai.configure(api_key=self.api_key)
        
        # Now the model is dynamic. If not specified, it uses the default.
        self.model = genai.GenerativeModel(modelo) 
        
        self.personalidad = personalidad
        self.herramientas = herramientas if herramientas else {}
   
    def _preparar_prompt(self, task, tool_info=""):
        """Prepare final prompt for the LLM."""
        # Prompt
        return f"""
        {self.personalidad}
        
        CONTEXT: You have a task.
        USER'S TASK: "{task}"
        INFORMATION FROM YOUR TOOL: "{tool_info}"
        
        INSTRUCTION: Respond to the user maintaining your personality.
        """

    def ejecutar_tarea(self, task, tool_name=None, tool_args=None):
        tool_result = "(No tool used)"
        
        # The logic: If they tell me which tool to use, I use it.
        if tool_name and tool_name in self.herramientas:
            tool_function = self.herramientas[tool_name]
            if tool_args:
                # We execute the function with arguments
                tool_result = tool_function(tool_args)
                # --- CONCRETE LOGIC ---
                # If a tool was explicitly called and it returned a result, that's the final output.
                # This prevents the LLM from overriding the tool's direct output (e.g., delegation).
                if tool_result:
                    return {"output": tool_result, "log": f"Tool '{tool_name}' executed and returned a direct result.", "tool_result": tool_result}
            else:
                # We execute the function without arguments
                tool_result = tool_function()
        
        # Internal log
        agent_log = f"[{self.nombre}]: Received: '{task}'. Tool '{tool_name}' -> Result: '{tool_result}'."
        
        # If no tool was called or the tool returned nothing, the agent thinks and responds.
        full_prompt = self._preparar_prompt(task, tool_result)
        
        response = self.model.generate_content(full_prompt)

        return {
            "output": response.text.strip(),
            "log": agent_log,
            "tool_result": tool_result # We return this for the orchestrator
        }
                