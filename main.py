import pygame
import sys

# Inicializa o pygame
pygame.init()

# Tela
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CodeQuest - Fase 1: A Porta Secreta")

# Fonte
font = pygame.font.SysFont(None, 32)

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

input_text = ""
output_text = ""
fase_completada = False

def draw_text(text, x, y, color=BLACK):
    txt = font.render(text, True, color)
    screen.blit(txt, (x, y))

def verificar_codigo(codigo_digitado):
    try:
        local_vars = {}
        exec(codigo_digitado, {}, local_vars)
        if "senha" in local_vars and local_vars["senha"] == "python":
            return "✅ Correto! Porta aberta!", True
        else:
            return "❌ Senha incorreta. Tente novamente.", False
    except Exception as e:
        return f"⚠️ Erro: {e}", False

def main():
    global input_text, output_text, fase_completada
    clock = pygame.time.Clock()
    running = True

    while running:
        screen.fill(WHITE)

        draw_text("Desafio: Digite código para abrir a porta usando if", 40, 30)
        draw_text('Exemplo: senha = "python"', 40, 70)
        draw_text('         if senha == "python":', 40, 100)
        draw_text("             print('Porta aberta')", 40, 130)

        draw_text("Digite seu código abaixo (aperte Enter para executar):", 40, 180)
        draw_text(input_text + "|", 40, 220)

        if output_text:
            draw_text(output_text, 40, 270)

        if fase_completada:
            draw_text("🎉 Parabéns! Você concluiu a Fase 1!", 40, 320)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN and not fase_completada:
                if event.key == pygame.K_RETURN:
                    output_text, fase_completada = verificar_codigo(input_text)
                    input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

