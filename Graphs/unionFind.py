class UnionFind:
    def __init__(self, size: int):
        self.size = size
        self.parent = [i for i in range(size)]
        self.cardinality = [1] * size

    """ 
    costo: O(α(V)) dove α è la funziona inversa di ackermann che cresce in maniera estremamente lenta infatti α(x) <= 5 per x <=  2^65536
    quindi di fatto è considerabile costante
    """

    def find(self, item: int) -> int:
        if item != self.parent[item]:
            self.parent[item] = self.find(
                self.parent[item]
            )  # path compression, riduce da log(V) a α(V) il costo di finds
        return self.parent[item]

    """ 
    costo: O(α(V)) perché di fatto sto semplicemente chiamando due volte la find, il resto è costante
    """

    """
    va unito il set più piccolo a quello più grande per mantenere l'albero dei set
    più basso così che la find è più efficiente
    """

    def unify(self, a: int, b: int):
        a_root = self.find(a)
        b_root = self.find(b)
        if a_root != b_root:
            if self.cardinality[a_root] < self.cardinality[b_root]:
                self.parent[a_root] = b_root
                self.cardinality[b_root] += self.cardinality[a_root]
            else:
                self.parent[b_root] = self.parent[a_root]
                self.cardinality[a_root] += self.cardinality[b_root]

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)
