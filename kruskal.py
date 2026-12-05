"""โครงสร้างข้อมูล Disjoint Set Union (DSU) สำหรับตรวจจับวงจร (Cycle)"""

class DisjointSet:
    def __init__(self, vertices):
        # กำหนด parent เริ่มต้นให้ชี้ไปที่ตัวเอง และ rank เริ่มต้นเป็น 0
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    def find(self, item):
        """ค้นหาตัวแทนกลุ่ม (Root) พร้อมทำ Path Compression"""
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, root1, root2):
        """รวมกลุ่มสองกลุ่มเข้าด้วยกันตาม Rank (Union by Rank)"""
        if self.rank[root1] < self.rank[root2]:
            self.parent[root1] = root2
        elif self.rank[root1] > self.rank[root2]:
            self.parent[root2] = root1
        else:
            self.parent[root2] = root1
            self.rank[root1] += 1

"""
    ฟังก์ชัน Kruskal's Algorithm สำหรับหา Minimum Spanning Tree (MST)
    
    พารามิเตอร์:
        num_vertices (int): จำนวนจุดยอด (N)
        edges (list): รายการเส้นเชื่อมทั้งหมดในรูปแบบ [(u, v, weight), ...]
        
    คืนค่า:
        mst_edges (list): รายการเส้นเชื่อมใน MST ในรูปแบบ [(u, v, weight), ...]
        total_weight (int/float): น้ำหนักรวมของ MST
"""

def kruskal_mst(num_vertices, edges):
    mst_edges = []
    total_weight = 0

    # 1. รวบรวมจุดยอดทั้งหมดเพื่อสร้าง Disjoint Set
    vertices = set()
    for u, v, _ in edges:
        vertices.add(u)
        vertices.add(v)
    dsu = DisjointSet(vertices)

    # 2. เรียงลำดับเส้นเชื่อมทั้งหมดตามค่าน้ำหนัก (weight) จากน้อยไปมาก
    #    (หากน้ำหนักเท่ากัน Python จะเทียบ u, v ลำดับถัดไปให้อัตโนมัติ)
    sorted_edges = sorted(edges, key=lambda edge: (edge[2], edge[0], edge[1]))

    # 3. วนลูปพิจารณาเส้นเชื่อมทีละเส้น
    for u, v, weight in sorted_edges:
        root_u = dsu.find(u)
        root_v = dsu.find(v)

        # หากจุดยอดทั้งสองอยู่คนละกลุ่ม แสดงว่าการเชื่อมเส้นนี้ "ไม่ทำให้เกิดวงจร"
        if root_u != root_v:
            dsu.union(root_u, root_v)
            mst_edges.append((u, v, weight))
            total_weight += weight

            # หยุดการทำงานทันทีเมื่อได้เส้นเชื่อมครบ N - 1 เส้น
            if len(mst_edges) == num_vertices - 1:
                break

    return mst_edges, total_weight