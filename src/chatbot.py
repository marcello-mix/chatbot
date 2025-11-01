"""
Classe principal do Chatbot.
"""

import random
from typing import List

class Chatbot:
    """Um chatbot simples com respostas pré-definidas."""
    
    def __init__(self, name: str = "ChatBot"):
        """
        Inicializa o chatbot.
        
        Args:
            name (str): Nome do chatbot
        """
        self.name = name
        self.responses = {
            "saudacao": [
                "Olá! Como posso ajudar você hoje?",
                "Oi! Em que posso ser útil?",
                "Ei! Como você está?",
                "Olá! Prazer em falar com você!"
            ],
            "despedida": [
                "Tchau! Foi um prazer conversar!",
                "Até mais! Volte sempre!",
                "Bye! Tenha um ótimo dia!",
                "Até logo! 👋"
            ],
            "default": [
                "Interessante! Pode me contar mais sobre isso?",
                "Entendi. O que mais você gostaria de saber?",
                "Hmm, essa é uma boa pergunta!",
                "Legal! Continue...",
                "Pode elaborar mais sobre isso?"
            ]
        }
    
    def respond(self, message: str) -> str:
        """
        Gera uma resposta para a mensagem do usuário.
        
        Args:
            message (str): Mensagem do usuário
            
        Returns:
            str: Resposta do chatbot
        """
        message_lower = message.lower()
        
        # Verifica saudações
        if any(word in message_lower for word in ["oi", "olá", "ola", "hello", "hi"]):
            return random.choice(self.responses["saudacao"])
        
        # Verifica despedidas
        if any(word in message_lower for word in ["tchau", "bye", "adeus", "até"]):
            return random.choice(self.responses["despedida"])
        
        # Resposta padrão
        return random.choice(self.responses["default"])
    
    def add_response_category(self, category: str, responses: List[str]):
        """
        Adiciona uma nova categoria de respostas.
        
        Args:
            category (str): Nome da categoria
            responses (List[str]): Lista de respostas para a categoria
        """
        self.responses[category] = responses
    
    def get_name(self) -> str:
        """
        Retorna o nome do chatbot.
        
        Returns:
            str: Nome do chatbot
        """
        return self.name