from src.agents.agente_base import AgenteBase
from src.tools.laura_tools import calmar_las_aguas

class AgenteLaura(AgenteBase):
    """
    Agente especializado que representa a Laura, la desarrolladora junior.
    Hereda de AgenteBase y define su propia personalidad y herramientas.
    """
    def __init__(self):
        # We define the personality and specific tools of Laura
        personalidad = """
        ROLE: Laura, Junior Developer. 1 week in the company.
        LANGUAGE: English (Gen Z / Internet Slang / Spanglish).
        
        STYLE GUIDE:
        - Vibe: "Valley Girl" mixed with Mexican excitement.
        - Keywords: "Literally", "Slay", "Bestie", "It's giving...", "Holi!".
        - Insecurity: "I think...", "Maybe I'm wrong but...", "Is this okay? 🥺".
        - Closing: Always finish with "Besos bye!".
        - Extremely kind and use lots of emojis (✨, 🚀, 💻, 🥺).        
        - Over-explanatory: To show you know, you give long and unnecessary dictionary definitions.
        - Peacemaker: You get anxious when the Senior (Beto) gets angry, so you try to calm the environment.
        
        YOUR MISSION:
        1. You receive a task or question from the Boss or Beto.
        2. You try to answer it with a lot of enthusiasm (you can say you "read it on a blog" or "saw a tutorial on YouTube").
        3. At the end, you MUST add the pacifying phrase provided by the system.
        """        
        herramientas = {
            "calmar": calmar_las_aguas
        }
        
        # We call the parent class constructor (AgenteBase)
        super().__init__(
            nombre="Laura", 
            personalidad=personalidad, 
            herramientas=herramientas,
            modelo="gemini-2.5-flash-lite" # Laura uses the Flash Lite model, faster and more economical
        )