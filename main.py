import os
import dfs_bfs
import dijkstra
import kruskal
import prim

# ==========================================
# 1. ส่วนรับข้อมูล (Input)
# ==========================================
def parse_graph_tokens(tokens):
    """แปลงข้อมูลตัวเลขจากไฟล์หรือคีย์บอร์ดให้เป็นโครงสร้างกราฟ"""
    if len(tokens) < 2:
        raise ValueError("ข้อมูลไม่ครบถ้วน (ต้องมีอย่างน้อย N และ M)")

    num_nodes = int(tokens[0])
    num_edges = int(tokens[1])

    if len(tokens) < 2 + (num_edges * 3):
        raise ValueError(f"จำนวนข้อมูลเส้นเชื่อมไม่ครบตาม M = {num_edges}")

    # โครงสร้างกราฟ:
    # - adj_list: {u: [(weight, v), ...]} ใช้กับ dfs, bfs, dijkstra, prim
    # - edges: [(u, v, weight), ...] ใช้กับ kruskal
    adj_list = {i: [] for i in range(num_nodes)}
    edges = []

    pos = 2
    for _ in range(num_edges):
        u = int(tokens[pos])
        v = int(tokens[pos + 1])
        w = int(tokens[pos + 2])
        pos += 3

        adj_list[u].append((w, v))
        adj_list[v].append((w, u))
        edges.append((u, v, w))

    return num_nodes, num_edges, adj_list, edges


def load_graph_from_file(filename):
    """อ่านข้อมูลกราฟจากไฟล์ข้อความ (.txt) รองรับทั้งชื่อไฟล์ตรงๆ และในโฟลเดอร์ Test_Case"""
    filepath = filename
    if not os.path.exists(filepath):
        # ค้นหาในโฟลเดอร์ Test_Case ให้อัตโนมัติหากผู้ใช้พิมพ์แค่ชื่อไฟล์ (เช่น test1.txt)
        alt_path = os.path.join("Test_Case", filename)
        if os.path.exists(alt_path):
            filepath = alt_path
        else:
            raise FileNotFoundError(filename)

    with open(filepath, "r", encoding="utf-8") as f:
        tokens = f.read().split()
    if not tokens:
        raise ValueError("ไฟล์ข้อมูลว่างเปล่า")
    return parse_graph_tokens(tokens)


def input_graph_manually():
    """รับข้อมูลกราฟผ่านคีย์บอร์ดโดยตรง"""
    print("\nป้อนข้อมูลกราฟ (บรรทัดแรก N M ตามด้วย u v w จำนวน M บรรทัด):")
    first_line = input().strip()
    tokens = first_line.split()
    num_edges = int(tokens[1])

    for _ in range(num_edges):
        tokens.extend(input().strip().split())

    return parse_graph_tokens(tokens)


def get_valid_vertex(prompt_text, num_nodes):
    """รับค่าหมายเลขจุดยอดและตรวจสอบให้อยู่ในช่วง 0 ถึง N-1"""
    while True:
        try:
            v = int(input(prompt_text))
            if 0 <= v < num_nodes:
                return v
            print(f"จุดยอดไม่ถูกต้อง กรุณาระบุเลขระหว่าง 0 ถึง {num_nodes - 1}")
        except ValueError:
            print("กรุณากรอกเป็นตัวเลขจำนวนเต็ม")


# ==========================================
# 2. ส่วนแสดงผล (Output)
# ==========================================
def display_traversal_result(algo_name, order, tree):
    print(f"\n--- ผลลัพธ์ของ {algo_name} ---")
    print("ลำดับการเยี่ยมชม (Visit Order):", " -> ".join(str(x) for x in order))
    if tree:
        print("เส้นเชื่อมของต้นไม้ (Tree Edges):", " ".join(f"({u},{v})" for u, v in tree))
    else:
        print("เส้นเชื่อมของต้นไม้ (Tree Edges): ไม่มี")


def display_dijkstra_result(src, dst, path, total_weight):
    print("\n--- ผลลัพธ์ของ Dijkstra's Algorithm ---")
    if path is None:
        print(f"ไม่มีเส้นทางเชื่อมต่อจากจุด {src} ไปยังจุด {dst}")
    else:
        print(f"เส้นทางที่สั้นที่สุด ({src} -> {dst}):", " -> ".join(str(x) for x in path))
        print(f"น้ำหนักรวมน้อยที่สุด = {total_weight}")


def display_mst_result(algo_name, mst_edges, total_weight):
    print(f"\n--- ผลลัพธ์ของ {algo_name} ---")
    print("เส้นเชื่อมของ MST ที่เลือก:")
    if not mst_edges:
        print("  ไม่มีเส้นเชื่อม")
    else:
        for u, v, w in mst_edges:
            print(f"  ({u}, {v}) น้ำหนัก = {w}")
    print(f"น้ำหนักรวมของ MST = {total_weight}")


# ==========================================
# 3. ส่วนควบคุมการทำงานหลักและเมนู (Main)
# ==========================================
def main():
    print("=== โปรแกรมประมวลผลกราฟ CSS113 ===")
    print("เลือกรูปแบบการนำเข้าข้อมูลกราฟ:")
    print("1. อ่านจากไฟล์ข้อความ (.txt)")
    print("2. ป้อนข้อมูลกราฟผ่านคีย์บอร์ดโดยตรง")
    input_mode = input("เลือกวิธีนำเข้าข้อมูล (1-2): ").strip()

    try:
        if input_mode == "1":
            filename = input("ระบุชื่อไฟล์ข้อมูลกราฟ (เช่น test1.txt): ").strip()
            num_nodes, num_edges, adj_list, edges = load_graph_from_file(filename)
        elif input_mode == "2":
            num_nodes, num_edges, adj_list, edges = input_graph_manually()
        else:
            print("ตัวเลือกไม่ถูกต้อง")
            return

        print(f"\nโหลดข้อมูลสำเร็จ: จำนวนจุดยอด (N) = {num_nodes}, จำนวนเส้นเชื่อม (M) = {num_edges}")
    except FileNotFoundError:
        print("ไม่พบไฟล์ที่ระบุ กรุณาตรวจสอบชื่อไฟล์ในโฟลเดอร์ Test_Case")
        return
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอ่านข้อมูล: {e}")
        return

    while True:
        print("\n==========================================")
        print("เลือกอัลกอริทึมที่ต้องการรัน:")
        print("1. Depth-First Search (DFS)")
        print("2. Breadth-First Search (BFS)")
        print("3. Dijkstra's Algorithm (หาเส้นทางสั้นที่สุด)")
        print("4. Prim's Algorithm (หา MST)")
        print("5. Kruskal's Algorithm (หา MST)")
        print("0. ออกจากโปรแกรม")
        print("==========================================")

        choice = input("เลือกเมนู (0-5): ").strip()

        if choice == "1":
            start = get_valid_vertex(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): ", num_nodes)
            order, tree = dfs_bfs.dfs(num_nodes, adj_list, start)
            display_traversal_result("Depth-First Search (DFS)", order, tree)

        elif choice == "2":
            start = get_valid_vertex(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): ", num_nodes)
            order, tree = dfs_bfs.bfs(num_nodes, adj_list, start)
            display_traversal_result("Breadth-First Search (BFS)", order, tree)

        elif choice == "3":
            src = get_valid_vertex(f"ระบุจุดยอดต้นทาง (0 ถึง {num_nodes - 1}): ", num_nodes)
            dst = get_valid_vertex(f"ระบุจุดยอดปลายทาง (0 ถึง {num_nodes - 1}): ", num_nodes)
            path, total_weight = dijkstra.dijkstra(num_nodes, adj_list, src, dst)
            display_dijkstra_result(src, dst, path, total_weight)

        elif choice == "4":
            start = get_valid_vertex(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): ", num_nodes)
            mst_edges, total_weight = prim.prim_mst(num_nodes, adj_list, start)
            display_mst_result("Prim's Algorithm", mst_edges, total_weight)

        elif choice == "5":
            mst_edges, total_weight = kruskal.kruskal_mst(num_nodes, edges)
            display_mst_result("Kruskal's Algorithm", mst_edges, total_weight)

        elif choice == "0":
            print("จบการทำงานของโปรแกรม")
            break
        else:
            print("เมนูไม่ถูกต้อง กรุณาเลือกเลข 0-5")


if __name__ == "__main__":
    main()
