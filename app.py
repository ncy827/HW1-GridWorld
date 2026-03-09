from flask import Flask, render_template, request, jsonify
import numpy as np
import random

app = Flask(__name__)

grid_size = 5


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create_grid", methods=["POST"])
def create_grid():

    global grid_size

    data = request.get_json()

    grid_size = int(data["n"])

    return jsonify({"size": grid_size})


@app.route("/generate_policy")
def generate_policy():

    actions = ["↑","↓","←","→"]

    policy = [[random.choice(actions) for _ in range(grid_size)] for _ in range(grid_size)]

    return jsonify(policy)


@app.route("/policy_evaluation")
def policy_evaluation():

    gamma = 0.9
    step_reward = -1
    goal_reward = 10

    V = np.zeros((grid_size, grid_size))

    terminal = (grid_size-1, grid_size-1)

    actions = {
        "↑":(-1,0),
        "↓":(1,0),
        "←":(0,-1),
        "→":(0,1)
    }

    # -------- Value Iteration --------

    for _ in range(200):

        newV = V.copy()

        for i in range(grid_size):
            for j in range(grid_size):

                if (i,j) == terminal:
                    newV[i][j] = goal_reward
                    continue

                values = []

                for a in actions:

                    di,dj = actions[a]

                    ni = i + di
                    nj = j + dj

                    if ni < 0 or ni >= grid_size or nj < 0 or nj >= grid_size:
                        ni,nj = i,j

                    if (ni,nj) == terminal:
                        val = goal_reward
                    else:
                        val = step_reward + gamma * V[ni][nj]

                    values.append(val)

                newV[i][j] = max(values)

        V = newV


    # -------- Extract Optimal Policy --------

    optimal_policy = [["" for _ in range(grid_size)] for _ in range(grid_size)]

    for i in range(grid_size):
        for j in range(grid_size):

            if (i,j) == terminal:
                optimal_policy[i][j] = "G"
                continue

            values = {}
            best = -9999

            for a in actions:

                di,dj = actions[a]

                ni = i + di
                nj = j + dj

                if ni < 0 or ni >= grid_size or nj < 0 or nj >= grid_size:
                    ni,nj = i,j

                if (ni,nj) == terminal:
                    val = goal_reward
                else:
                    val = step_reward + gamma * V[ni][nj]

                values[a] = val

                best = max(best,val)

            arrows = ""

            for a in values:
                if abs(values[a]-best) < 1e-6:
                    arrows += a

            optimal_policy[i][j] = arrows


    return jsonify({
        "V": V.tolist(),
        "policy": optimal_policy
    })


if __name__ == "__main__":
    app.run(debug=True)