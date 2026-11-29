class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        neighbours = set()

        for place_id in self.assets:
            place = self.city.places[place_id]
            neighbours.update(place.neighbours)

        opportunities = neighbours - self.assets
        bids = []

        for place_id in sorted(opportunities):
            place = self.city.places[place_id]
            ask_price = place.latest_price

            if self.profits >= ask_price:
                spread = self.profits - ask_price
                # Rule used: bid_price = self.profits
                bid_price = self.profits
                if self.city.bid_fraction != 1.0:
                    bid_price = ask_price + self.city.bid_fraction * spread

                bids.append({
                    "place_id": place_id,
                    "seller_id": place.host_id,
                    "buyer_id": self.host_id,
                    "spread": self.profits - ask_price,
                    "bid_price": self.profits,
                })

        return bids
