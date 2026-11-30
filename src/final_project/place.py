from statistics import fmean


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        size = self.city.size
        x = self.place_id % size
        y = self.place_id // size

        self.neighbours = []
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue

                neighbour_x = x + dx
                neighbour_y = y + dy
                if 0 <= neighbour_x < size and 0 <= neighbour_y < size:
                    neighbour_id = neighbour_x + neighbour_y * size
                    self.neighbours.append(neighbour_id)

        self.area = int(x >= size / 2) + 2 * int(y >= size / 2)
        minimum_rate, maximum_rate = self.city.area_rates[self.area]
        self.rate = self.city.rng.randint(minimum_rate, maximum_rate)
        self.price = {0: 900 * self.rate}

    @property
    def latest_price(self):
        return self.price[max(self.price)]

    def update_occupancy(self):
        average_rate = fmean(
            place.rate
            for place in self.city.places
            if place.area == self.area
        )

        if self.rate > average_rate:
            self.occupancy = self.city.rng.randint(5, 15)
        else:
            self.occupancy = self.city.rng.randint(10, 20)
            