from models.popullation import Population
from config import *
import numpy as np

class SIRD:

    def __init__(self, popullation: Population):
        self.popullation = popullation

    def update(self):
        self._update_susceptible()
        self._update_infected()
        self._enforce_boundaries()
    
    def _update_susceptible(self):
        for agent in self.popullation.agents:
            if agent.state == "susceptible":
                for other in self.popullation.agents:
                    if other.state == "infected":
                        distance = np.sqrt((agent.x - other.x) ** 2 + (agent.y - other.y) ** 2)
                        
                        # Calculate infection probability with mask effectiveness
                        base_infection_prob = INFECTION_RATE
                        if agent.wearing_mask:
                            base_infection_prob -= MASK_EFFECTIVENESS
                        
                        # Check for infection
                        if distance <= INFECTION_RADIUS and np.random.random() <= base_infection_prob:
                            agent.state = "infected"
                            break

    def _update_infected(self):
        for agent in self.popullation.agents:
            if agent.state == "infected":
                agent.time += 1
                if agent.time >= MINIMUM_INFECTION_TIME:
                    # First check for recovery
                    if np.random.random() <= RECOVERY_RATE:
                        agent.state = "recovered"
                    # Then check for death (only if not recovered)
                    elif np.random.random() <= MORTALITY_RATE:
                        agent.state = "dead"
    
    def _enforce_boundaries(self):
        """Keep agents within the simulation boundaries"""
        for agent in self.popullation.agents:
            if agent.state != "dead":  # Dead agents don't move
                # X-axis boundaries
                if agent.x < 0:
                    agent.x = 0
                elif agent.x > WIDTH:
                    agent.x = WIDTH
                
                # Y-axis boundaries
                if agent.y < 0:
                    agent.y = 0
                elif agent.y > HEIGHT:
                    agent.y = HEIGHT