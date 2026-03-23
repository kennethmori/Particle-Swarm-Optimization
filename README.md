# Particle Swarm Optimization

## Description

Particle Swarm Optimization, or PSO, is an optimization technique inspired by the way birds or fish move in groups. In PSO, each particle is a possible solution. The particles move through the search space, learn from their own best result, and also learn from the best result found by the whole swarm. Over time, the swarm moves closer to a strong solution.

## How It Works

1. Create many particles as possible solutions.
2. Check how good each particle is.
3. Let each particle remember its own best position.
4. Let the swarm follow the best position found by the group.
5. Repeat until the swarm reaches a better solution.

## Examples

### 1. Student Service Center Location at USM

Particle Swarm Optimization can be used at the University of Southern Mindanao to find a good location for a student service center or help desk. If different buildings and departments have different numbers of students, PSO can search for the position that is most convenient for the largest number of students.

### 2. Wi-Fi Router Placement at USM

Particle Swarm Optimization can also be used at the University of Southern Mindanao to find a good position for a Wi-Fi router in a building. The algorithm can test many possible positions and improve them until it finds a spot that gives better coverage to classrooms or laboratories.

## Demo Files

- `service_center_pso_demo.py` shows a simple PSO example for placing a student service center near USM buildings and departments.
- `wifi_router_pso_demo.py` shows a simple PSO example for placing a Wi-Fi router near classrooms or laboratories.

## Summary

Particle Swarm Optimization improves solutions by letting many particles move together and learn from the best positions. It is useful for location planning, routing, design, and other optimization problems.
