# HW1-GridWorld

# GridWorld Policy Evaluation

## Project Overview

This project implements a simple **GridWorld environment** using **Flask and JavaScript**.

The system allows users to generate an \(n \times n\) grid and visualize **policies and state values** based on reinforcement learning principles.

Users can interact with the environment by defining:

- Start state
- Goal state
- Obstacles

The system then computes and displays the **value of each state \(V(s)\)**.

---

## Demo

![GridWorld Demo](gridworld_demo.png)

Each cell displays:

- State ID
- Policy arrow
- State value

Example:

```
12
→↓
3.45
```

This means the optimal action from this state can be **Right or Down**, and the expected value is **3.45**.

---

# Features

### Generate Grid

Users can generate a grid between **3 × 3 and 10 × 10**.

Each grid cell represents a **state** in the environment.

---

### Environment Setup

Users can click on cells to define:

- **Start state** (green)
- **Goal state** (red)
- **Obstacle states** (gray)

This allows flexible configuration of the GridWorld environment.

---

### Random Policy Generation

Click **Random Policy** to generate a random action for each state.

Possible actions:

- ↑ Up
- ↓ Down
- ← Left
- → Right

---

### Value Computation

Click **Evaluate Policy** to compute the value of each state.

The system iteratively updates values using reinforcement learning principles.

Environment parameters:

- Discount factor \( \gamma = 0.9 \)
- Step reward = -1
- Goal reward = +10

---

# Reinforcement Learning Model

The value of each state is computed using the **Bellman Optimality Equation**.

```
V(s) = max_a [ R(s,a) + γ V(s') ]
```

Where:

- \(V(s)\) = value of state \(s\)
- \(R(s,a)\) = reward for action \(a\)
- \(γ\) = discount factor
- \(s'\) = next state

The algorithm repeatedly updates the value function until convergence and then extracts the optimal policy.

---

# Project Structure

```
project/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── script.js
│   └── style.css
│
├── gridworld_demo.png
│
└── README.md
```

---

# How to Run

## Install dependencies

```
pip install flask numpy
```

## Run the server

```
python app.py
```

## Open in browser

```
http://127.0.0.1:5000
```

---

# Usage

1. Enter grid size (3–10)
2. Click **Generate Square**
3. Click cells to set start, goal, and obstacles
4. Click **Random Policy**
5. Click **Evaluate Policy**

The grid will display:

- Policy arrows
- State value \(V(s)\)

---

# Technologies Used

- Python
- Flask
- NumPy
- HTML
- CSS
- JavaScript

---

# Learning Objectives

This project demonstrates:

- GridWorld environment modeling
- Reinforcement learning value iteration
- Policy visualization
- Web-based interaction using Flask

---

# Author

Reinforcement Learning course assignment.
