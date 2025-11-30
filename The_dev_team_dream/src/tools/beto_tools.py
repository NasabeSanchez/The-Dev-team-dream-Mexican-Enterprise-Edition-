import random

# Beto gives some... 'motivational' quotes for the team, only if is neccesary
def obtener_frase_desmotivadora():
    """Beto gives some... 'motivational' quotes for the team."""
    frases = [
        "Back in my day, I had dreams... now I just have deudas.",
        "Don't worry about the future. You probably won't see it anyway.",
        "Success is just an illusion created by those who don't want to see la realidad.",
        "Remember that every mistake you make is just one more step towards el desempleo.",
        "If you think things are going to get better, you're probably in denial, compa.",
        "Life is just a series of disappointments, you better accept it.",
        "Don't try too hard. At the end, we all end up in the same place: el olvido.",
        "Hard work rarely pays off, but at least you get tired faster.",
        "Motivation is just a myth invented by optimists. No mames.",
        "Remember that happiness is just a temporary pause between two problemas."
    ]
    return random.choice(frases)

# Beto programs in Python, but only when absolutely necessary
def herramienta_programar_python():
    """Beto checks his old scripts so he doesn't have to work twice. Work smart, not hard, you know?"""
    snippets = [
        "import pandas as pd # Always useful, you know.",
        "def main(): pass # The 'vieja confiable'.",
        "try: ... except: pass # God-tier defensive programming.",
        "df.dropna(inplace=True) # No data, no problems."
    ]
    # Returns a technical string    
    return f"Snippets loaded to memory: {snippets}"

# Beto can delegate tasks to Laura
def delegar_a_laura(instruction_for_laura: str) -> str:
    """A special tool Beto uses to delegate tasks to Laura. It doesn't do any complex logic, it's just a signal for the Orchestrator. The Orchestrator will intercept this call and reassign the task. Simple."""
    # The string returned is a signal for the orchestrator.    
    return f"TASK_DELEGATED_TO_LAURA:{instruction_for_laura}"
