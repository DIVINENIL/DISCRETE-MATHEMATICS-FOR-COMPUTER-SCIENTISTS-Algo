"""
DFS และ BFS สำหรับกราฟไม่มีทิศทางที่มีน้ำหนัก

โครงสร้างกราฟที่ใช้ (เหมือน main.py):
    adj_list = {u: [(weight, v), ...]}

ทั้งสองฟังก์ชันคืนค่า:
    order (list) : ลำดับการเยี่ยมชม
    tree  (list) : เส้นเชื่อมของต้นไม้จากการค้นหา [(u, v), ...]
                   โดยมีจำนวน N - 1 เส้น เมื่อกราฟเชื่อมต่อกัน

หมายเหตุ: ไม่ใช้ไลบรารีใดๆ (Stack/Queue สร้างจาก list พื้นฐาน)
"""


def dfs(num_vertices, adj_list, start):
    """Depth-First Search (ไม่ใช้ recursion)"""
    visited = [False] * num_vertices
    stack = [(start, -1)]          # (จุดยอด, พ่อ)
    order = []
    tree = []

    while stack:
        u, parent = stack.pop()
        if visited[u]:
            continue

        visited[u] = True
        order.append(u)
        if parent != -1:
            tree.append((parent, u))

        # เรียงเพื่อนบ้านจากน้อยไปมาก แล้ว push แบบย้อนกลับ
        # เพื่อให้เพื่อนบ้านที่เลขน้อยถูกเยี่ยมก่อน (ผลลัพธ์คงที่)
        neighbors = sorted(v for _, v in adj_list.get(u, []))
        for v in reversed(neighbors):
            if not visited[v]:
                stack.append((v, u))

    return order, tree


def bfs(num_vertices, adj_list, start):
    """Breadth-First Search (ใช้ list เป็น queue ด้วยตัวชี้ head)"""
    visited = [False] * num_vertices
    queue = [start]
    head = 0
    order = []
    tree = []

    visited[start] = True
    while head < len(queue):
        u = queue[head]
        head += 1
        order.append(u)

        for _, v in sorted(adj_list.get(u, []), key=lambda x: x[1]):
            if not visited[v]:
                visited[v] = True
                tree.append((u, v))
                queue.append(v)

    return order, tree


# ------------------------------------------------------------------
# โหมดรันเดี่ยว:  python dfs_bfs.py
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


def _print_result(name, order, tree):
    print("\n--- %s ---" % name)
    print("ชื่อวิธี    :", name)
    print("Visit order :", " -> ".join(str(x) for x in order))
    print("Tree edges  :", " ".join("(%d,%d)" % e for e in tree))


if __name__ == "__main__":
    filename = input("ชื่อไฟล์กราฟ: ").strip()
    n, adj_list = _load_graph(filename)
    start = int(input("จุดยอดเริ่มต้น: "))

    if not (0 <= start < n):
        print("จุดยอดไม่ถูกต้อง")
    else:
        order, tree = dfs(n, adj_list, start)
        _print_result("DFS", order, tree)

        order, tree = bfs(n, adj_list, start)
        _print_result("BFS", order, tree)
