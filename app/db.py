"""A stand-in for a real datastore. Keeps the sample app dependency-free."""


class _Collection:
    def __init__(self, name):
        self.name = name
        self.rows = []

    def insert(self, row):
        self.rows.append(row)
        return row

    def remove(self, row):
        if row in self.rows:
            self.rows.remove(row)
        return row

    def __len__(self):
        return len(self.rows)


class _Db:
    def __init__(self):
        self.orders = _Collection("orders")


db = _Db()
