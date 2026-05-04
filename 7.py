agent_x, agent_y = 2, 2
points = {(1, 1), (5, 5), (0, 3)} # Множ безоп точек
closest_point = None #перемен для хран ближ точки и мин расст
min_distance = float('inf')  #бесконеч
for point in points:
    x, y = point
    distance = abs(agent_x - x) + abs(agent_y - y) #Манх расст
    if distance < min_distance:
        min_distance = distance
        closest_point = point
print(f"Ближ точка к агенту: {closest_point}")
print(f"Расстояние: {min_distance}")