def recommend_resources(predicted_demand, seat_capacity):

    occupancy = predicted_demand / seat_capacity

    if occupancy > 1.2:
        return "Severe overcrowding predicted. Add new train service."

    elif occupancy > 1.0:
        return "Overcrowding expected. Add 3 extra coaches."

    elif occupancy > 0.9:
        return "High demand expected. Add 1–2 coaches."

    elif occupancy < 0.5:
        return "Low demand. Reduce coaches to optimize resources."

    else:
        return "Current allocation is optimal."