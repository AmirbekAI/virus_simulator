import numpy as np
import random
import math
from config import SPEED, HOME_PULL, TRAVEL_PROBABILITY, RETURN_PROBABILITY, SOCIAL_DISTANCE, REPULSION_FORCE, SOCIAL_DISTANCING_MODE

class Agent:

    def __init__(self, x, y, wearing_mask=True, follows_social_distance=True):
        #Position
        self.x = x
        self.y = y
        #State
        self.state = "susceptible"
        #Time Infected
        self.time = 0
        #Travel variables
        self.travel_time = 0
        self.travel_duration = 0
        self.travel_mode = "local"
        #home_coordinates
        self.home_x = self.x
        self.home_y = self.y

        self.wearing_mask = wearing_mask
        self.follows_social_distance = follows_social_distance

        

    def move(self, agents):

        self._update_travel()
        if self.travel_mode == "local":
            self._move_locally(agents)
        elif self.travel_mode == "travelling":
            self._travel(agents)
        elif self.travel_mode == "returning":
            self._return_back(agents)

    def _update_travel(self):

        if self.travel_time >= self.travel_duration:

            if self.travel_mode == "local":
                if random.random() <= TRAVEL_PROBABILITY:
                    self.travel_duration = random.randint(20,100)
                    self.travel_mode = "travelling"
                else:
                    self.travel_duration = random.randint(10, 50)

            elif self.travel_mode == "travelling":
                if random.random() <= RETURN_PROBABILITY:
                    self.travel_duration = random.randint(50, 100)
                    self.travel_mode = "returning"

                    if hasattr(self, 'travel_angle'):
                        delattr(self, 'travel_angle')
                else:
                    self.travel_duration = random.randint(10, 40)

            elif self.travel_mode == "returning":
                self.travel_duration = random.randint(30, 100)
                self.travel_mode = "local"

            self.travel_time = 0
            

    def _move_locally(self, agents):

        self.travel_time += 1

        random_angle = random.uniform(0, 2 * math.pi)

        speed = SPEED * random.uniform(0.5, 1.5)

        dx = speed * math.cos(random_angle)
        dy = speed * math.sin(random_angle)

        if SOCIAL_DISTANCING_MODE == "ON" and self.follows_social_distance == True:
            dx, dy = self._avoid_people(agents, dx, dy)

        if random.random() < HOME_PULL:

            home_dx = (self.home_x - self.x) * 0.01
            home_dy = (self.home_y - self.y) * 0.01

            dx += home_dx
            dy += home_dy

        self.x += dx
        self.y += dy

    def _travel(self, agents):

        self.travel_time += 1

        if not hasattr(self, 'travel_angle'):
            self.travel_angle = random.uniform(0, 2 * math.pi)

        angle = self.travel_angle + random.uniform(-0.2, 0.2)

        speed = SPEED * random.uniform(2, 4)

        dx = speed * math.cos(angle)
        dy = speed * math.sin(angle)

        if SOCIAL_DISTANCING_MODE == "ON" and self.follows_social_distance == True:
            dx, dy = self._avoid_people(agents, dx, dy)

        self.x += dx
        self.y += dy

    def _return_back(self, agents):

        self.travel_time += 1
        
        dx = (self.home_x - self.x)
        dy = (self.home_y - self.y)

        magnitude = math.sqrt(dx**2 + dy**2)

        if SPEED >= magnitude:

            self.travel_mode = "local"
            self.travel_duration = random.randint(50, 200)
            self.travel_time = 0

            self.x = self.home_x
            self.y = self.home_y

        else:
            dx = dx / magnitude
            dy = dy / magnitude

            speed = SPEED * random.uniform(0.2, 1.1)

            if SOCIAL_DISTANCING_MODE == "ON" and self.follows_social_distance == True:
                dx, dy = self._avoid_people(agents, dx, dy)

            self.x += dx * speed
            self.y += dy * speed

    def _avoid_people(self, agents, dx, dy):
        force_x, force_y = 0, 0

        for other in agents:
            if other != self:
                dx_temp = self.x - other.x
                dy_temp = self.y - other.y
                distance = np.sqrt(dx_temp ** 2 + dy_temp ** 2)
                
                # Avoid division by zero
                if distance > 0 and distance <= SOCIAL_DISTANCE:
                    force_x += dx_temp / distance
                    force_y += dy_temp / distance

        dx, dy = dx + force_x * REPULSION_FORCE, dy + force_y * REPULSION_FORCE

        return dx, dy

        

            




