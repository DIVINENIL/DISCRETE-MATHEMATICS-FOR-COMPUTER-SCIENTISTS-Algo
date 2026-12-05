"""
Dijkstra's Algorithm สำหรับหาเส้นทางที่สั้นที่สุด
บนกราฟไม่มีทิศทางที่มีน้ำหนัก (น้ำหนักต้องไม่ติดลบ)

โครงสร้างกราฟที่ใช้ (เหมือน main.py):
    adj_list = {u: [(weight, v), ...]}

ฟังก์ชันคืนค่า:
    path         (list) : เส้นทางจาก src ถึง dst เช่น [0, 1, 2, 4]
    total_weight (int)  : น้ำหนักรวมน้อยที่สุด (float('inf') ถ้าไปไม่ถึง)

หมายเหตุ: ไม่ใช้ไลบรารีใดๆ (ไม่ใช้ heapq) — หาจุดที่ระยะทางน้อยสุด
ด้วยการวนหาเอง จึงมีความซับซ้อน O(V^2)
"""


def dijkstra(num_vertices, adj_list, src, dst):
    INF = float("inf")
    dist = [INF] * num_vertices
    prev = [-1] * num_vertices
    done = [False] * num_vertices

    dist[src] = 0

    for _ in range(num_vertices):
        # 1. หาจุดยอดที่ยังไม่ยืนยันและมี dist น้อยสุด
        u = -1
        for i in range(num_vertices):
            if not done[i] and (u == -1 or dist[i] < dist[u]):
                u = i

        if u == -1 or dist[u] == INF:
            break

        done[u] = True

        # 2. Relax เส้นเชื่อมของ u
        for w, v in adj_list.get(u, []):
            if not done[v] and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u

    if dist[dst] == INF:
        return None, INF

    # 3. ไล่ prev ย้อนกลับเพื่อสร้างเส้นทาง
    path = []
    cur = dst
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    return path, dist[dst]


# ------------------------------------------------------------------
# โหมดรันเดี่ยว:  python dijkstra.py
# ------------------------------------------------------------------
def _load_graph(filename):
    with open(filename, "r", encoding="utf-8") as f:
        tokens = f.read().split()

    n = int(tokens[0])
    m = int(tokens[1])
    adj_list = {i: [] for i in range(n)}

    pos = 2
    for _ in range(m):
        u = int(tokens[pos])
        v = int(tokens[pos + 1])
        w = int(tokens[pos + 2])
        pos += 3
        adj_list[u].append((w, v))     # ไม่มีทิศทาง -> เก็บสองทาง
        adj_list[v].append((w, u))

    return n, adj_list


if __name__ == "__main__":
    filename = input("ชื่อไฟล์กราฟ: ").strip()
    n, adj_list = _load_graph(filename)

    src = int(input("ต้นทาง : "))
    dst = int(input("ปลายทาง: "))

    if not (0 <= src < n and 0 <= dst < n):
        print("จุดยอดไม่ถูกต้อง")
    else:
        path, total = dijkstra(n, adj_list, src, dst)
        print("\n--- Dijkstra ---")
        if path is None:
            print("ไม่มีเส้นทางจาก %d ไป %d" % (src, dst))
        else:
            print("Source      :", src)
            print("Destination :", dst)
            print("Path        :", " -> ".join(str(x) for x in path))
            print("Total weight:", total)
