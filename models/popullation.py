from config import *
from .agent import Agent
import numpy as np

class Population:

    def __init__(self, arrangement='clustered', mask_rate=0.5, social_distance_rate=0.5, size=POPULATION_SIZE):

        self.agents = []
        self.arrangement = arrangement
        self.mask_rate = mask_rate
        self.social_distance_rate = social_distance_rate
        self.size = size
        self.init_population()

    def init_population(self):

        if self.arrangement == "random":
            self._init_random()
        elif self.arrangement == "clustered":
            self._init_clustered()
        elif self.arrangement == "grid":
            self._init_grid()
        
        self._infect_population()

    def _init_random(self):

        self.agents = [Agent(np.random.uniform(1, WIDTH -1), np.random.uniform(1, HEIGHT - 1), 
                             True if np.random.random() <= self.mask_rate else False, 
                             True if np.random.random() <= self.social_distance_rate else False) for _ in range(self.size)]

    def _init_clustered(self):

        margin = 20

        clusters = [(np.random.uniform(margin, WIDTH - margin), np.random.uniform(margin, HEIGHT - margin)) for _ in range(NUM_CLUSTERS)]

        for _ in range(self.size):
            cluster_idx = np.random.randint(0, len(clusters))
            random_cluster = clusters[cluster_idx]
            
            x = np.random.normal(random_cluster[0], WIDTH/20)
            y = np.random.normal(random_cluster[1], HEIGHT/20)

            x = max(0, min(x, WIDTH))
            y = max(0, min(y, HEIGHT))

            self.agents.append(Agent(x, y,  
                                     True if np.random.random() <= self.mask_rate else False, 
                                     True if np.random.random() <= self.social_distance_rate else False))

    def _init_grid(self):

        grid_size = int(np.ceil(np.sqrt(self.size)))
        space_between_agents = WIDTH / grid_size
        
        count = 0
        for i in range(grid_size):
            for j in range(grid_size):
                if count >= self.size:
                    return
                x = i * space_between_agents + np.random.uniform(0, space_between_agents/2)
                y = j * space_between_agents + np.random.uniform(0, space_between_agents/2)

                self.agents.append(Agent(
                    x, y,
                    True if np.random.random() <= self.mask_rate else False,
                    True if np.random.random() <= self.social_distance_rate else False
                ))
                count += 1

    def _infect_population(self):

        number_of_infected = int(self.size * INFECTED_POPULATION_PROPORTION)

        for i in range(number_of_infected):
            if i < len(self.agents):
                self.agents[i].state = "infected"

    def update_population(self):
        
        for agent in self.agents:
            if agent.state != "dead":
                agent.move(self.agents)


           




