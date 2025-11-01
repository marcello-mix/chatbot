#!/usr/bin/env python3
"""
Chatbot Principal
Um chatbot simples para demonstração.
"""

from src.chatbot import Chatbot

def main():
    """Função principal do programa."""
    print("🤖 Bem-vindo ao Chatbot!")
    print("Digite 'sair' para encerrar o programa.\n")
    
    bot = Chatbot("ChatBot Assistant")
    
    while True:
        user_input = input("Você: ").strip()
        
        if user_input.lower() in ['sair', 'quit', 'exit']:
            print("Bot: Até logo! 👋")
            break
        
        if not user_input:
            continue
            
        response = bot.respond(user_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    main()