import random


DEFAULT_POINTS = {
    # Format: "Building Name": (x-coordinate, y-coordinate, student demand)
    "USM Library": (2.0, 5.0, 120),
    "USM Administration Building": (5.0, 5.0, 90),
    "USM CEIT": (4.0, 3.0, 140),
    "USM Student Center": (3.0, 1.0, 160),
    "USM Science Laboratory": (6.0, 2.0, 100),
}

SWARM_SIZE = 20
ITERATIONS = 60
INERTIA = 0.6
COGNITIVE = 1.4
SOCIAL = 1.4


def evaluate_position(position, demand_points):
    x_value, y_value = position
    score = 0.0

    for point_x, point_y, weight in demand_points.values():
        # Lower scores are better because they keep the center closer to high-demand buildings.
        score += ((x_value - point_x) ** 2 + (y_value - point_y) ** 2) * weight

    return score


def build_bounds(demand_points):
    x_values = [point[0] for point in demand_points.values()]
    y_values = [point[1] for point in demand_points.values()]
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


def run_pso(demand_points):
    bounds = build_bounds(demand_points)
    swarm = [create_particle(bounds) for _ in range(SWARM_SIZE)]
    global_best_position = None
    global_best_score = float("inf")

    for _ in range(ITERATIONS):
        for particle in swarm:
            current_score = evaluate_position(particle["position"], demand_points)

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
                # Each particle moves based on its own best result and the swarm's best result.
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


def get_user_points():
    print("Student Service Center PSO Demo")
    print("Press Enter to use the default USM buildings and student demand.")
    raw_count = input("Number of buildings or departments to enter (minimum 3): ").strip()

    if not raw_count:
        print("Using default USM data.\n")
        return DEFAULT_POINTS

    try:
        count = int(raw_count)
    except ValueError:
        print("Invalid number. Using default USM data.\n")
        return DEFAULT_POINTS

    if count < 3:
        print("At least 3 buildings or departments are needed. Using default USM data.\n")
        return DEFAULT_POINTS

    custom_points = {}
    print("Enter each building or department with coordinates and student demand.\n")

    for index in range(1, count + 1):
        while True:
            name = input(f"Building or department {index} name: ").strip()
            if not name:
                name = f"Location {index}"
            if name in custom_points:
                print("That name was already used. Please enter a different name.")
                continue
            break

        x_value = get_float_input(f"{name} x-coordinate: ")
        y_value = get_float_input(f"{name} y-coordinate: ")
        student_demand = get_int_input(f"{name} student demand: ", 1)
        custom_points[name] = (x_value, y_value, student_demand)

    print()
    return custom_points


def main():
    random.seed(9)
    demand_points = get_user_points()
    best_position, best_score = run_pso(demand_points)

    print("Best location found for the student service center:")
    print(f"x = {best_position[0]:.2f}, y = {best_position[1]:.2f}")
    print(f"Optimization score: {best_score:.2f}")


if __name__ == "__main__":
    main()
