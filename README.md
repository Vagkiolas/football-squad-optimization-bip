# football-squad-optimization-bip
Binary Integer Programming model in Python/Gurobi to find the optimal football lineup

Optimal Football Squad Selection via Binary Integer Programming (BIP)

![football-squad-optimization-bip](image.png)

Project Overview
This repository contains a mathematical optimization model designed to determine the optimal starting eleven for a professional football team. The project frames squad selection not just as a tactical choice, but as a complex Operations Research problem.

Using Olympiacos FC (2023-2024 season) as a case study, the model maximizes the overall team performance rating while strictly adhering to multiple tactical and positional constraints.

Data Engineering & Sources
A major challenge in sports analytics is quantifying player performance objectively. To overcome this, the model aggregates and normalizes data from two distinct sources:

Football Manager 2024 (FM24): Utilized globally by professional clubs as a legitimate scouting tool, providing deep, multi-parametric attributes for each player (scaled out of 20).

SofaScore: Providing real-world, empirical match ratings (scaled out of 10) for the 2023-2024 season.

The algorithm harmonizes these datasets to calculate a unified performance weight for each player based on their specific field position.

Methodology & Tech Stack
Language: Python

Optimization Engine: Gurobi Optimizer

Algorithm: Binary Integer Programming (BIP)

The core logic formulates objective functions to maximize the sum of player weights, subjected to constraints such as exact formation requirements (e.g., exactly 1 Goalkeeper, 4 Defenders, etc.), player availability, and positional familiarity.

Custom Sensitivity Analysis
A key highlight of this project is the implementation of a custom Sensitivity Analysis module. Since standard linear programming sensitivity methods (like shadow prices) do not seamlessly apply to discrete/integer problems, I developed a standalone Python script to iteratively test the model's robustness. This analyzes how variations in player ratings or tactical constraints impact the stability of the optimal lineup, providing realistic insights into team consistency.

Results
The algorithm successfully outputted highly realistic optimal lineups, proving the viability of mathematical programming in sports management. The custom sensitivity tests further highlighted the margins of error required to unseat a starting player.
