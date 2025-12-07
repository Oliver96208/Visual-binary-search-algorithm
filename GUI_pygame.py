import pygame
import random
import time
import sys

#variables for colors
WIDTH, HEIGHT = 800, 400
BG_COLOR = (255, 255, 255) # White background
BAR_COLOR = (0, 150, 255)  # Blue for default bars
SEARCH_COLOR = (255, 165, 0) # Orange for current search range
MID_COLOR = (255, 0, 0)    # Red for the midpoint
FOUND_COLOR = (0, 255, 0)  # Green when found
NUM_ELEMENTS = 10
SPEED = 1.5 # Delay in seconds between steps
pause = False


# Initialize Pygame
pygame.init()   
screen = pygame.display.set_mode((WIDTH, HEIGHT))  #Creates the main application window
pygame.display.set_caption("Binary Search Algorithm")  #Sets the window title   
screen.fill((255, 255, 255))  #Sets the background color to white
pygame.display.flip()  #Update the display

# Generate a sorted list of unique random numbers
array = sorted(random.sample(range(1, 100), NUM_ELEMENTS))
bar_width = WIDTH // NUM_ELEMENTS
max_val = max(array)
TARGET = array[random.randint(0, NUM_ELEMENTS - 1)]  # Randomly select a target from the array


def draw_text(text, position, color=(255, 255, 255)):
    font = pygame.font.Font(None, 36) #Create a font
    text_surface = font.render(text, True, color) #Render the text
    screen.blit(text_surface, position) #Draw the text on the screen
    pygame.display.flip() #Update the display

def draw_bars(screen, array, low, high, mid_idx, found_idx=-1): #Draws the current state of the array with colored highlights
        
    
        for i, val in enumerate(array):
            # Calculate bar height and position
            bar_height = int((val / max_val) * (HEIGHT - 50))
            x = i * bar_width
            y = HEIGHT - bar_height
            
            color = BAR_COLOR
            
            # Highlight current search range
            if low <= i <= high:
                color = SEARCH_COLOR
                
            # Highlight midpoint
            if i == mid_idx:
                color = MID_COLOR
                
            # Highlight if found
            if i == found_idx:
                color = FOUND_COLOR
                
            pygame.draw.rect(screen, color, (x, y, bar_width - 2, bar_height))
            draw_text(str(val), (x + bar_width/4, y - 15), (0, 0, 0))
            

        pygame.display.update()


def binary_search(array, target):    #Peforms binary search on a sorted array
    global pause , event
    low = 0 
    high = len(array) - 1
    found_idx = -1
    
    while pause == False:
        while low <= high:

            for event in pygame.event.get():    #Event loop to handle quitting the application
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

        
            mid = (low + high) // 2
            geusse = array[mid]
            
            # Draw the current state before we make the next comparison
            draw_bars(screen, array, low, high, mid)
            time.sleep(SPEED) # Pause so the user can see the change
            
            if geusse == target:
                found_idx = mid
                draw_bars(screen, array, low, high, mid, found_idx)
                print(f"Target found at index {mid}.")
                return mid
            elif geusse < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1 #Target not found

#  Main Loop 
running = True
search_started = False
result_index = -1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not search_started:
                search_started = True
                screen.fill(BG_COLOR)  # Clear screen before starting search
                # Run the algorithm in a separate step or generator for better control in complex apps
                # For this simple example, we just call the function directly
                result_index = binary_search(array, TARGET)
                search_started = False
         

    
    if not search_started:
        # Keep drawing the initial state or final result if the search isn't running
        draw_bars(screen, array, 0, len(array) - 1, -1, result_index)

        # Add text instructions on the screen
        font = pygame.font.Font(None, 30)
        instruction_text = font.render("Press SPACE to start search for " + str(TARGET), True, (0 , 0, 0))
        screen.blit(instruction_text, (WIDTH // 2 - instruction_text.get_width() // 2, 10))
        pygame.display.update()


pygame.quit()