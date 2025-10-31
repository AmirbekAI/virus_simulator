# Virus Distribution Simulator

A sophisticated agent-based simulation modeling viral spread through populations using the SIRD (Susceptible, Infected, Recovered, Dead) epidemiological model. This project provides a visual, real-time simulation framework to understand how diseases spread through communities based on individual behaviors and interventions.

## 🎯 Project Purpose

This simulator was developed to model pandemic dynamics and could serve as a valuable tool for **small cities and communities during future pandemics**. By simulating different intervention scenarios (mask usage, social distancing, travel restrictions), city planners and health officials can make data-driven decisions to protect their populations.

## 🌟 Features

- **Agent-Based Modeling**: Individual agents with realistic behaviors including movement, travel, and social distancing
- **SIRD Model**: Epidemiological modeling of Susceptible, Infected, Recovered, and Dead populations
- **Multiple Population Arrangements**: Clustered, random, and grid-based population distributions
- **Intervention Simulation**: 
  - Mask wearing with effectiveness modeling
  - Social distancing with configurable enforcement
  - Travel restrictions and lockdown scenarios
- **Real-Time Visualization**: Dual-panel visualization showing:
  - Agent positions and states in real-time
  - Statistical curves tracking all population states
- **Configurable Parameters**: Comprehensive configuration for all simulation aspects

## 📊 How It Works

Each agent in the simulation:
- Moves according to realistic patterns (local movement, travel, returning home)
- Interacts with other agents within an infection radius
- Can wear masks (reducing infection probability)
- Practices social distancing (automatically avoiding close contact)
- Transitions through SIRD states based on configurable probabilities

The simulation models realistic behaviors like:
- Home bias (agents tend to return to home locations)
- Travel patterns (agents occasionally travel with higher speed)
- Social distancing (agents avoid getting too close to others)
- Natural recovery and mortality rates

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- matplotlib
- numpy

### Installation

1. Clone the repository:
```bash
git clone https://github.com/AmirbekAI/virus_simulator.git
cd virus_simulator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Simulation

Simply run:
```bash
python main.py
```

A window will open with:
- **Left panel**: Real-time visualization of agents (color-coded by state)
- **Right panel**: Statistical curves showing population state over time

## ⚙️ Configuration

All simulation parameters can be customized in `config.py`:

### Population Parameters
- `POPULATION_SIZE`: Total number of agents (default: 500)
- `NUM_CLUSTERS`: Number of population clusters (default: 4)
- `INFECTED_POPULATION_PROPORTION`: Initial infected rate (default: 0.1)

### Virus Parameters
- `INFECTION_RADIUS`: Distance for transmission (default: 5)
- `INFECTION_RATE`: Base infection probability (default: 0.4)
- `MASK_EFFECTIVENESS`: Reduction in infection probability (default: 0.3)
- `RECOVERY_RATE`: Chance of recovery per time step (default: 0.2)
- `MORTALITY_RATE`: Chance of death per time step (default: 0.05)
- `MINIMUM_INFECTION_TIME`: Min time before recovery/death (default: 100)

### Behavioral Parameters
- `SPEED`: Agent movement speed (default: 3)
- `SOCIAL_DISTANCE`: Minimum acceptable distance (default: 3)
- `REPULSION_FORCE`: Force applied when distancing (default: 1.3)
- `HOME_PULL`: Tendency to return home (default: 0.1)
- `TRAVEL_PROBABILITY`: Chance to start traveling (default: 0.01)
- `RETURN_PROBABILITY`: Chance to return from travel (default: 0.8)

### Intervention Settings
- `SOCIAL_DISTANCING_MODE`: "ON" or "OFF" (default: "ON")

## 🔬 Potential Applications

- **City Planning**: Simulate disease spread in specific urban layouts
- **Policy Testing**: Evaluate intervention strategies before implementation
- **Education**: Teach epidemiological concepts through visualization
- **Research**: Study disease dynamics under various conditions
- **Emergency Planning**: Prepare healthcare systems for surge capacity

## 🤝 Contributing

**This project needs your help!** While this simulator demonstrates valuable concepts, there's tremendous potential for improvement to make it a truly useful tool for cities during pandemics.

### Areas for Improvement

- **Real GIS Integration**: Incorporate actual city maps and geographic data
- **Healthcare Capacity**: Model hospital bed availability and ICU limits
- **Contact Tracing**: Implement and visualize contact tracing systems
- **Vaccination Campaigns**: Add vaccination with efficacy models
- **Multiple Variants**: Support for different virus strains
- **Age Demographics**: Model different risk groups
- **Economic Impact**: Track economic effects of interventions
- **Hospital Staff**: Simulate healthcare worker exhaustion
- **Data Export**: Export simulation results for analysis
- **Web Interface**: Create a user-friendly web dashboard
- **Multi-city Models**: Simulate spread between connected cities
- **Historical Comparison**: Compare against real pandemic data

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Contributions of all kinds are welcome:
- Bug fixes
- New features
- Documentation improvements
- Performance optimizations
- UI/UX enhancements
- Research and validation

## 📝 Future Vision

We envision this simulator evolving into a comprehensive pandemic planning tool where:
- City officials can upload their specific demographics and geography
- Planners can test intervention strategies in a safe virtual environment
- Healthcare systems can predict surge capacity needs
- Citizens can understand the impact of their behavior choices

**Your contribution could directly help save lives during future pandemics.**

## 📄 License

This project is open source and available for modification and distribution.

## 🙏 Acknowledgments

Built to contribute to better pandemic preparedness. Every contribution brings us closer to protecting our communities.

## 🔗 Repository

https://github.com/AmirbekAI/virus_simulator.git

---

**Remember**: Small improvements can lead to big impacts. Together, we can build tools that help communities navigate crises more effectively.

