from flask import Flask, render_template, request, jsonify
import numpy as np
import random

app = Flask(__name__)

grid_size = 5
policy = []   # ⭐ 存 policy（關鍵）


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create_grid", methods=["POST"])
def create_grid():

    global grid_size, policy

    data = request.get_json()
    grid_size = int(data["n"])

    policy = []  # reset policy

    return jsonify({"size": grid_size})


@app.route("/generate_policy")
def generate_policy():

    global policy

    actions = ["↑","↓","←","→"]

    policy = [[random.choice(actions) for _ in range(grid_size)] for _ in range(grid_size)]

    return jsonify(policy)


@app.route("/policy_evaluation")
def policy_evaluation():

    global policy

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

    # ⭐ Policy Evaluation（重點）
    for _ in range(200):

        newV = V.copy()

        for i in range(grid_size):
            for j in range(grid_size):

                if (i,j) == terminal:
                    newV[i][j] = goal_reward
                    continue

                action = policy[i][j]   # ⭐ 固定 policy

                di, dj = actions[action]

                ni = i + di
                nj = j + dj

                # 撞牆
                if ni < 0 or ni >= grid_size or nj < 0 or nj >= grid_size:
                    ni, nj = i, j

                if (ni,nj) == terminal:
                    newV[i][j] = goal_reward
                else:
                    newV[i][j] = step_reward + gamma * V[ni][nj]

        V = newV

    return jsonify({
        "V": V.tolist(),
        "policy": policy   # ⭐ 回傳原本 policy
    })


if __name__ == "__main__":
    app.run(debug=True)
