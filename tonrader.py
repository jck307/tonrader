class Row:
    def __init__(self, *indexes, modulus=12):
        if len(indexes) == 1 and indexes[0] is not int:
            indexes = indexes[0]
        for i in indexes:
            assert type(i) is int
        self.indexes = indexes
        self.modulus = modulus

    @classmethod
    def from_intervals(cls, root, intervals, modulus=12):
        result = [root]
        for i in intervals:
            result.append((result[-1] + i) % modulus)
        return cls(result, modulus=modulus)

    def derive_from_intervals(self, root, intervals):
        return __class__.from_intervals(root, intervals, modulus=self.modulus)

    def derive(self, indexes):
        return __class__(*indexes, modulus=self.modulus)

    def __len__(self):
        return len(self.indexes)

    def __mul__(self, factor):
        return self.multiply(factor)

    def __add__(self, rhs):
        if type(rhs) is int:
            return self.transpose(rhs)
        elif type(rhs) is __class__:
            return self.join(rhs)
        else:
            raise TypeError

    def __repr__(self):
        return "ToneRow(" + ", ".join([str(i) for i in self.indexes]) + ")"

    def __getitem__(self, i):
        return self.indexes[i]

    def __eq__(self, other):
        return self.indexes == other.indexes

    def transpose(self, n):
        return self.derive([(i + n) % self.modulus for i in self.indexes])

    def multiply(self, factor):
        return self.derive([(i * factor) % self.modulus for i in self.indexes])

    def count(self, n):
        return self.indexes.count(n)

    def valid(self):
        for i in range(self.modulus):
            if i not in self.indexes:
                return False
        return len(self) == self.modulus

    def r(self):
        # retrograde
        return self.derive(reversed(self.indexes))

    def i(self):
        # inversion
        return self.derive([self.modulus-1-i for i in self.indexes])

    def ri(self):
        # retrograde inversion
        return self.r().i()

    def rotate(self, count):
        count = count % len(self)
        return self.derive(
            (self.indexes[len(self)-count:] + self.indexes[:len(self)-count])
        )

    def normalize(self):
        return self + (-self[0])

    def join(self, other):
        return self.derive((self.indexes + other.indexes))

    def repeat(self, count):
        return self.derive(self.indexes * count)

    def merge(self, other, mode):
        assert len(self) == len(other)
        assert (len(self) * 2) % len(mode) == 0
        assert set(list(mode)) == {"a", "b"}
        assert mode.count("a") == mode.count("b")
        result = []
        self_i = 0
        other_i = 0
        for i in range(len(self)*2):
            match mode[i%len(mode)]:
                case "a":
                    result.append(self[self_i])
                    self_i += 1
                case "b":
                    result.append(other[other_i])
                    other_i += 1
        return self.derive(result)

    def swap(self, a, b):
        indexes = list(self.indexes)
        new_b = indexes[a]
        indexes[a] = indexes[b]
        indexes[b] = new_b
        return self.derive(indexes)

    def split(self, divisions):
        parts = []
        for i in range(divisions):
            parts.append(self.part(divisions, i))
        return parts

    def part(self, divisions, n):
        assert len(self) % divisions == 0
        part_len = int(len(self) / divisions)
        start = n*part_len
        return self.derive(self.indexes[start:start+part_len])

    def intervals(self, absolute=True, include_last=True):
        def conditional_abs(v):
            return abs(v) if absolute else v
        return self.derive([
            conditional_abs(
                self[(i+1) % self.modulus] - self[i]
            ) for i in range(len(self) - (0 if include_last else 1))
        ])

