import random # Importa a biblioteca para gerar números aleatórios

def iniciar_jogo():
    print("=========================================")
    print("🔮 BEM-VINDO AO ADIVINHE O NÚMERO! 🔮")
    print("=========================================")
    print("Eu estou pensando em um número entre 1 e 100...")

    # Computador sorteia o número
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    
    while True:
        try:
            # Solicita um palpite ao usuário
            palpite_str = input("\nDigite o seu palpite: ")
            palpite = int(palpite_str)
            tentativas += 1
            
            # Verifica o palpite
            if palpite == numero_secreto:
                print(f"\n🎉 PARABÉNS! Você acertou o número {numero_secreto}!")
                print(f"🏆 Você venceu em {tentativas} tentativas.")
                break # Sai do loop e encerra o jogo
                
            elif palpite < numero_secreto:
                print("📈 Tente um número MAIOR...")
                
            else:
                print("📉 Tente um número MENOR...")
                
        except ValueError:
            print("⚠️ Opa! Isso não parece ser um número válido.")

    print("\nObrigado por jogar! Execute o programa novamente para jogar de novo.")

if __name__ == "__main__":
    iniciar_jogo()
