import random


DEFAULT_ROOMS = {
    # Format: "Room Name": (x-coordinate, y-coordinate, estimated users)
    "Lab 1": (1.0, 5.0, 35),
    "Lab 2": (5.0, 5.0, 30),
    "Classroom A": (2.0, 2.0, 25),
    "Classroom B": (6.0, 2.0, 20),
    "Faculty Room": (3.5, 3.5, 15),
}

SWARM_SIZE = 20
ITERATIONS = 60
INERTIA = 0.6
COGNITIVE = 1.4
SOCIAL = 1.4


def evaluate_router_position(position, room_points):
    x_value, y_value = position
    score = 0.0

    for point_x, point_y, users in room_points.values():
        distance_squared = (x_value - point_x) ** 2 + (y_value - point_y) ** 2
        # Lower scores are better because the router stays closer to rooms with more users.
        score += distance_squared * users

    return score


def build_bounds(room_points):
    x_values = [point[0] for point in room_points.values()]
    y_values = [point[1] for point in room_points.values()]
    return min(x_values), max(x_values), min(y_values), max(y_values)


def clamp_position(position, bounds):
    min_x, max_x, min_y, max_y = bounds
    x_value = min(max(position[0], min_x), max_x)
    y_value = min(max(position[1], min_y), max_y)
    return [x_value, y_value]


def create_particle(bounds):
    min_x, max_x, min_y, max_y = bounds
    return {
        "position": [
            random.uniform(min_x, max_x),
            random.uniform(min_y, max_y),
        ],
        "velocity": [
            random.uniform(-1.0, 1.0),
            random.uniform(-1.0, 1.0),
        ],
        "best_position": None,
        "best_score": float("inf"),
    }


def run_pso(room_points):
    bounds = build_bounds(room_points)
    swarm = [create_particle(bounds) for _ in range(SWARM_SIZE)]
    global_best_position = None
    global_best_score = float("inf")

    for _ in range(ITERATIONS):
        for particle in swarm:
            current_score = evaluate_router_position(particle["position"], room_points)

            if current_score < particle["best_score"]:
                particle["best_score"] = current_score
                particle["best_position"] = particle["position"][:]

            if current_score < global_best_score:
                global_best_score = current_score
                global_best_position = particle["position"][:]

        for particle in swarm:
            for index in range(2):
                r1 = random.random()
                r2 = random.random()
                # The new velocity combines momentum, personal experience, and group experience.
                personal_pull = COGNITIVE * r1 * (
                    particle["best_position"][index] - particle["position"][index]
                )
                social_pull = SOCIAL * r2 * (
                    global_best_position[index] - particle["position"][index]
                )

                particle["velocity"][index] = (
                    INERTIA * particle["velocity"][index] + personal_pull + social_pull
                )
                particle["position"][index] += particle["velocity"][index]

            particle["position"] = clamp_position(particle["position"], bounds)

    return global_best_position, global_best_score


def get_float_input(prompt):
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number.")


def get_int_input(prompt, minimum_value):
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if value < minimum_value:
            print(f"Please enter a number greater than or equal to {minimum_value}.")
            continue

        return value


def get_user_rooms():
    print("Wi-Fi Router PSO Demo")
    print("Press Enter to use the default room layout.")
    raw_count = input("Number of rooms or labs to enter (minimum 3): ").strip()

    if not raw_count:
        print("Using default room data.\n")
        return DEFAULT_ROOMS

    try:
        count = int(raw_count)
    except ValueError:
        print("Invalid number. Using default room data.\n")
        return DEFAULT_ROOMS

    if count < 3:
        print("At least 3 rooms or labs are needed. Using default room data.\n")
        return DEFAULT_ROOMS

    custom_rooms = {}
    print("Enter each room or lab with coordinates and estimated users.\n")

    for index in range(1, count + 1):
        while True:
            name = input(f"Room or lab {index} name: ").strip()
            if not name:
                name = f"Room {index}"
            if name in custom_rooms:
                print("That name was already used. Please enter a different name.")
                continue
            break

        x_value = get_float_input(f"{name} x-coordinate: ")
        y_value = get_float_input(f"{name} y-coordinate: ")
        users = get_int_input(f"{name} estimated users: ", 1)
        custom_rooms[name] = (x_value, y_value, users)

    print()
    return custom_rooms


def main():
    random.seed(13)
    room_points = get_user_rooms()
    best_position, best_score = run_pso(room_points)

    print("Best Wi-Fi router position found:")
    print(f"x = {best_position[0]:.2f}, y = {best_position[1]:.2f}")
    print(f"Optimization score: {best_score:.2f}")


if __name__ == "__main__":
    main()
