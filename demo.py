from src.Map2d import Map2d

map_object = Map2d(52,26)
map_object.make_map('maps/map.xlsx')

# print the first row
for j in range(25, 0, -1):
    s = []
    for i in range(52):
        guy = map_object.mapa[i][j].node_type
        s.append(guy)
    print(s)
