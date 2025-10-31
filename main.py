from visualization.visualization import Visualizer
import matplotlib.pyplot as plt

def main():
    # Create visualizer
    visualizer_engine = Visualizer()
    
    # Create and store animation (important to keep reference)
    anim = visualizer_engine.animate()
    
    # Store reference to prevent garbage collection
    plt._animation = anim
    
    # Display plot and keep window open
    plt.show()

if __name__ == "__main__":
    main()

