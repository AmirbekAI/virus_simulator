import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from models.popullation import Population
from models.sird import SIRD
import numpy as np
from config import *

class Visualizer:

    def __init__(self):
        # Create figure with two subplots
        self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(15, 7))
        
        # Initialize population and SIRD model
        self.population = Population()
        self.sird = SIRD(popullation=self.population)

        # Initialize data structures
        self.scatters = {}
        self.lines = {}
        self.time = 0
        self.counts_history = {
            "susceptible": [],
            "recovered": [],
            "dead": [],
            "infected": []
        }
        
        # Initialize counts
        count = {"susceptible": 0, "infected": 0, "dead": 0, "recovered": 0}
        for agent in self.population.agents:
            state = agent.state
            count[state] += 1
            
        for state in count:
            self.counts_history[state].append(count[state])
            
        # Initialize plots
        self.init_plots()

    def init_plots(self):
        # Setup agent position plot
        self.ax1.clear()
        self.ax1.set_xlim(0, WIDTH)
        self.ax1.set_ylim(0, HEIGHT)
        self.ax1.set_xlabel("X")
        self.ax1.set_ylabel("Y")
        self.ax1.set_title("Agents")
        self.ax1.grid(True)

        # Setup statistics plot
        self.ax2.clear()
        self.ax2.set_xlim(0, 100)
        self.ax2.set_ylim(0, self.population.size)
        self.ax2.set_xlabel("Time")
        self.ax2.set_ylabel("Count")
        self.ax2.set_title("Statistics")
        self.ax2.grid(True)

        # Initialize scatter plots for each state
        self.scatters = {}
        for state in COLORS:
            self.scatters[state] = self.ax1.scatter([], [], s=10, color=COLORS[state], label=state.capitalize())
        self.ax1.legend(loc='upper right', ncol=2)

        # Initialize line plots for each state
        self.lines = {}
        for state in COLORS:
            self.lines[state], = self.ax2.plot([], [], color=COLORS[state], label=state.capitalize(), linewidth=2)
        self.ax2.legend(loc='upper right', ncol=2)
        
        return list(self.scatters.values()) + list(self.lines.values())
    
    def update(self, frame):
        # Update simulation
        self.population.update_population()
        self.sird.update()
        self.time += 1

        # Count agents by state
        count = {"susceptible": 0, "infected": 0, "dead": 0, "recovered": 0}
        for agent in self.population.agents:
            state = agent.state
            count[state] += 1

        # Update history
        for state in count:
            self.counts_history[state].append(count[state])

        # Update scatter plots
        for state in COLORS:
            agents = [agent for agent in self.population.agents if agent.state == state]
            if agents:
                x = [a.x for a in agents]
                y = [a.y for a in agents]
                self.scatters[state].set_offsets(np.column_stack((x, y)))
            else: 
                self.scatters[state].set_offsets(np.zeros((0, 2)))

        # Update line plots
        for state in COLORS:
            self.lines[state].set_data(range(len(self.counts_history[state])), self.counts_history[state])

        # Adjust x-axis if needed
        if self.time >= self.ax2.get_xlim()[1]:
            self.ax2.set_xlim(0, self.time + 100)

        return list(self.scatters.values()) + list(self.lines.values())
    
    def animate(self):
        anim = FuncAnimation(
            self.fig,
            self.update,
            init_func=self.init_plots,
            frames=None,
            interval=1000/FPS,
            blit=False,  # Changed to False for better updating
            cache_frame_data=False
        )
        plt.tight_layout()
        return anim

            



        
