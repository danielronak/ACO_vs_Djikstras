# Ant Colony Optimization vs Dijkstra's Algorithm

### Supply Chain Cost Optimization Using Swarm Intelligence

This project implements the **Ant Colony Optimization (ACO)** algorithm
and compares its performance with **Dijkstra's shortest path algorithm**
for cost minimization in a multi-entity supply chain network.

The goal is to determine the **most cost-efficient path** from a source
node to a consumer node in a weighted directed graph representing a
supply chain.

------------------------------------------------------------------------

## 🚚 Problem Overview

Modern supply chains involve multiple entities:

-   Suppliers\
-   Manufacturers\
-   Distributors\
-   Consumers

These entities are modeled as **nodes** in a graph, and the
transportation or operational cost between them is represented as
**weighted edges**.

------------------------------------------------------------------------

## 🐜 Ant Colony Optimization (ACO)

ACO is a bio-inspired metaheuristic based on how real ants find food
using pheromone trails.

### Key Concepts

-   Pheromone Trails (τ) -- Ants deposit pheromones on good paths\
-   Heuristic Value (η) -- Based on inverse of cost\
-   Exploration vs Exploitation -- Balanced using parameters\
-   Evaporation -- Prevents premature convergence

### Important Parameters

  Parameter   Meaning
  ----------- -------------------------------
  α (alpha)   Influence of pheromone trails
  β (beta)    Influence of heuristic (cost)
  ρ (rho)     Pheromone evaporation rate
  Q           Pheromone deposit factor
  k           Number of ants
  N           Number of iterations

------------------------------------------------------------------------

## 📍 Dijkstra's Algorithm

Dijkstra's algorithm is a deterministic shortest-path algorithm that
works well in static networks but does not adapt to dynamic changes.

------------------------------------------------------------------------

## ⚖️ ACO vs Dijkstra

  Feature                 ACO                         Dijkstra
  ----------------------- --------------------------- ---------------
  Type                    Heuristic / Probabilistic   Deterministic
  Adaptability            High                        Low
  Handles Dynamic Costs   Yes                         No
  Risk of Local Minimum   Low                         Higher
  Computation Cost        Higher                      Lower

------------------------------------------------------------------------

## 🧠 Methodology

1.  Construct a directed weighted graph (supply chain network)\
2.  Initialize pheromone levels on edges\
3.  Ants traverse from source to destination\
4.  Compute total cost of each path\
5.  Update pheromones based on path quality\
6.  Apply evaporation\
7.  Repeat for multiple iterations\
8.  Compare final ACO path with Dijkstra result

------------------------------------------------------------------------

## 🖥️ Technologies Used

-   Python\
-   Jupyter Notebook\
-   NumPy\
-   NetworkX\
-   Matplotlib

------------------------------------------------------------------------

## 📊 Results

ACO identifies the global minimum cost path and improves convergence
through pheromone reinforcement over iterations, outperforming static
approaches in adaptability.

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Parallelized ACO implementation\
-   Hybrid ACO + Genetic Algorithm\
-   Real-time dynamic cost updates\
-   ML-based parameter tuning

------------------------------------------------------------------------

## 👨‍💻 Author

Ronak Daniel\
AI & Optimization Enthusiast
