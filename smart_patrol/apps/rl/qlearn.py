# apps/rl/qlearn.py
import numpy as np, json
from .env import PatrolEnv

def train_q(env, episodes=200, steps=200, alpha=0.3, gamma=0.95, epsilon=0.2):
    Q = np.zeros((env.max_x, env.max_y, env.action_space_n))
    for ep in range(episodes):
        s = env.reset()
        for _ in range(steps):
            if np.random.rand() < epsilon:
                a = np.random.randint(env.action_space_n)
            else:
                a = np.argmax(Q[s[0], s[1], :])
            s2, r, done, _ = env.step(a)
            Q[s[0], s[1], a] = (1-alpha)*Q[s[0], s[1], a] + alpha*(r + gamma*np.max(Q[s2[0], s2[1], :]))
            s = s2
    return Q

def derive_route(env, Q, steps=120):
    s = env.reset()
    route = [env.pos]
    for _ in range(steps-1):
        a = np.argmax(Q[s[0], s[1], :])
        s, _, _, _ = env.step(a)
        route.append(env.pos)
    return route

if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--hotspots", default="apps/rl/artifacts/hotspots.json")
    parser.add_argument("--max_x", type=int, default=30)
    parser.add_argument("--max_y", type=int, default=30)
    parser.add_argument("--start_x", type=int, default=0)
    parser.add_argument("--start_y", type=int, default=0)
    parser.add_argument("--episodes", type=int, default=400)
    parser.add_argument("--steps", type=int, default=150)
    parser.add_argument("--hour", type=int, default=18)
    parser.add_argument("--out", default="apps/rl/artifacts/route_rl.json")
    args = parser.parse_args()

    env = PatrolEnv(args.hotspots, args.max_x, args.max_y, (args.start_x,args.start_y), hour=args.hour)
    Q = train_q(env, episodes=args.episodes, steps=args.steps)
    route = derive_route(env, Q, steps=args.steps)
    out = {"hour": args.hour, "route": route, "steps": args.steps, "start": [args.start_x,args.start_y]}
    json.dump(out, open(args.out, "w"))
    print(f"Saved RL route to {args.out}")
