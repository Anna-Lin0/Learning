import pygame #type: ignore
import sys
from csv import writer
import torch
from torch import nn


# ---------- Game settings ----------
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60

PADDLE_WIDTH = 10
PADDLE_HEIGHT = 80
PADDLE_SPEED = 6

BALL_SIZE = 12
BALL_SPEED_X = 5
BALL_SPEED_Y = 5

BG_COLOR = (0, 0, 0)
PADDLE_COLOR = (255, 255, 255)
BALL_COLOR = (255, 255, 255)
TEXT_COLOR = (200, 200, 200)


class Paddle:
    def __init__(self, x, y, width, height, speed):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed

    def move(self, direction, screen_height):
        # direction: -1 up, 1 down, 0 stay
        # self.rect.y += direction * self.speed
        # print(direction)


        # Clamp to screen
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height
        

    def draw(self, surface):
        pygame.draw.rect(surface, PADDLE_COLOR, self.rect)



class Ball:
    def __init__(self, x, y, size, speed_x, speed_y):
        self.rect = pygame.Rect(x, y, size, size)
        self.vx = speed_x
        self.vy = speed_y

    def reset(self, x, y, speed_x, speed_y):
        self.rect.x = x
        self.rect.y = y
        self.vx = speed_x
        self.vy = speed_y


    def update(self, screen_width, screen_height, paddle):
    # Move ball
        self.rect.x += self.vx
        self.rect.y += self.vy

        # Bounce off top and bottom
        if self.rect.top <= 0 or self.rect.bottom >= screen_height:
            self.vy = -self.vy

        # Bounce off right wall
        if self.rect.right >= screen_width:
            self.vx = -self.vx
            self.rect.right = screen_width  # keep it from getting stuck offscreen

        # Bounce off left paddle
        if self.rect.colliderect(paddle.rect):
            self.vx = -self.vx
            # Move ball slightly to the right to avoid sticking
            self.rect.left = paddle.rect.right

        # If ball goes off left, reset to center
        if self.rect.left <= 0:
            self.reset(
                screen_width // 2 - BALL_SIZE // 2,
                screen_height // 2 - BALL_SIZE // 2,
                -self.vx,
                -self.vy
            )
        

    def draw(self, surface):
        pygame.draw.rect(surface, BALL_COLOR, self.rect)

# device = torch.accelerator.current_accelerator().type if torch.accelerator.is_available() else "gpu"
device = torch.device("mps")

class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear_relu_stack = nn.Sequential(
            # running the layers (they go back and forth between the linear(Input784 values and outputs 512) and ReLU(activation))
            nn.Linear(4, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    # how its moving through the model
    def forward(self, x):
        logits = self.linear_relu_stack(x)
        return logits





def get_state(ball, paddle, screen_width, screen_height):
    """
    This function returns the current game state as numbers.
    You can log this later as input to your model.

    Example state:
        [ball_x_norm, ball_y_norm, vx_norm, vy_norm, paddle_y_norm]
    where everything is roughly in range -1 to 1 or 0 to 1.
    """
    ball_x = ball.rect.centerx / screen_width
    ball_y = ball.rect.centery / screen_height
    vx = ball.vx / max(abs(BALL_SPEED_X), 1)
    vy = ball.vy / max(abs(BALL_SPEED_Y), 1)
    paddle_y = paddle.rect.centery / screen_height
    
    
    return [round(ball_x, 2), round(ball_y,2), round(vx,2), round(vy,2), round(paddle_y,2)]


def main():
    model = NeuralNetwork().to(device)  
    model.load_state_dict(torch.load('model_weights.pth', weights_only=True))
    model.eval()


    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pong for ML")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 24)

    # Create paddle and ball
    paddle = Paddle(
        x=20,
        y=SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2,
        width=PADDLE_WIDTH,
        height=PADDLE_HEIGHT,
        speed=PADDLE_SPEED
    )

    ball = Ball(
        x=SCREEN_WIDTH // 2 - BALL_SIZE // 2,
        y=SCREEN_HEIGHT // 2 - BALL_SIZE // 2,
        size=BALL_SIZE,
        speed_x=BALL_SPEED_X,
        speed_y=BALL_SPEED_Y
    )

    running = True

    while running:
        clock.tick(FPS)

        # ---------- Event handling ----------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # ---------- Player input ----------
       
        input = get_state(ball, paddle, SCREEN_WIDTH, SCREEN_HEIGHT)
        tensor = torch.FloatTensor(input[0: -1])
        tensor = tensor.to(device)
        output = model(tensor)
        target_y_norm = output.item()
        target_y = target_y_norm * (SCREEN_HEIGHT - PADDLE_HEIGHT)
        delta = target_y - paddle.rect.y

        DEADZONE = 0.2
        if abs(delta) > DEADZONE:
            paddle.rect.y += PADDLE_SPEED * (1 if delta > 0 else -1)
        print(paddle.rect.y)

      

        # direction = 0
        # if (paddle.rect.y - output) > 0:
        #     direction = 1
        # elif (paddle.rect.y -output) < 0:
        #     direction = -1

        

        # This is where you later replace "direction" with your model prediction
        # For example:
        # state = get_state(ball, paddle, SCREEN_WIDTH, SCREEN_HEIGHT)
        # direction = model_decision(state)
        #
        # Keep that for later, when you write your training and inference code.

        # Move paddle

        # paddle.move(, SCREEN_HEIGHT)
        print(output)



        # Update ball
        old_x = ball.rect.x
        ball_data = ball.update(SCREEN_WIDTH, SCREEN_HEIGHT, paddle)

        # Simple scoring rule: whenever the ball bounces off the paddle
        
        # ---------- Drawing ----------
        screen.fill(BG_COLOR)
        paddle.draw(screen)
        ball.draw(screen)

        #------------CSV File generation----------------

        # with open("/Users/annalin/code/personal/Learning/ML/Ping Pong/data.csv", 'a+', newline='') as write_obj:
        #     csv_writer = writer(write_obj)
        #     csv_writer.writerow(get_state(ball, paddle, SCREEN_WIDTH, SCREEN_HEIGHT))
        




        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
