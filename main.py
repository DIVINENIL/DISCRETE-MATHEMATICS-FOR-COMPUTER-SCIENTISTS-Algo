import kruskal
import prim
import dfs_bfs
import dijkstra

# ==========================================
# 1. ส่วนรับข้อมูล (Input)
# ==========================================
def parse_graph_lines(lines):
    """แปลงรายการข้อความบรรทัด N M และ u v w ให้เป็นโครงสร้างกราฟ"""
    first_line = lines[0].split()
    num_nodes = int(first_line[0])
    num_edges = int(first_line[1])

    adj_list = {i: [] for i in range(num_nodes)}
    edges = []

    for i in range(1, num_edges + 1):
        u, v, w = map(int, lines[i].split())
        adj_list[u].append((w, v))
        adj_list[v].append((w, u))
        edges.append((u, v, w))

    return num_nodes, num_edges, adj_list, edges


def load_graph_from_file(filename):
    """วิธีที่ 1: อ่านกราฟจากไฟล์ข้อความ (.txt) ตามข้อกำหนดหลักของโจทย์"""
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        raise ValueError("ไฟล์ข้อมูลว่างเปล่า")
    return parse_graph_lines(lines)


def input_graph_manually():
    """วิธีที่ 2: รับข้อมูลกราฟผ่านคีย์บอร์ด (input) โดยตรง"""
    print("\nป้อนข้อมูลกราฟ (บรรทัดแรก N M ตามด้วย u v w จำนวน M บรรทัด):")
    first_line = input().strip()
    num_nodes, num_edges = map(int, first_line.split())
    
    lines = [first_line]
    for _ in range(num_edges):
        edge_line = input().strip()
        lines.append(edge_line)
        
    return parse_graph_lines(lines)


# ==========================================
# 2. ส่วนแสดงผล (Output)
# ==========================================
def display_mst_result(algo_name, mst_edges, total_weight):
    print(f"\n--- ผลลัพธ์ของ {algo_name} ---")
    print("เส้นเชื่อมของ MST ที่เลือก:")
    for u, v, w in mst_edges:
        print(f"  ({u}, {v}) น้ำหนัก = {w}")
    print(f"น้ำหนักรวมของ MST = {total_weight}")


def display_search_result(algo_name, order, tree_edges):
    print(f"\n--- ผลลัพธ์ของ {algo_name} ---")
    print("ชื่อวิธี    :", algo_name)
    print("ลำดับเยี่ยมชม:", " -> ".join(str(x) for x in order))
    print("เส้นเชื่อมของต้นไม้จากการค้นหา:")
    for u, v in tree_edges:
        print(f"  ({u}, {v})")


def display_shortest_path(src, dst, path, total_weight):
    print("\n--- ผลลัพธ์ของ Dijkstra ---")
    if path is None:
        print(f"ไม่มีเส้นทางจาก {src} ไป {dst}")
        return
    print("ต้นทาง     :", src)
    print("ปลายทาง    :", dst)
    print("เส้นทาง     :", " -> ".join(str(x) for x in path))
    print("น้ำหนักรวม  :", total_weight)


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
        if input_mode == '1':
            filename = input("ระบุชื่อไฟล์ข้อมูลกราฟ (เช่น test1.txt): ").strip()
            num_nodes, num_edges, adj_list, edges = load_graph_from_file(filename)
        elif input_mode == '2':
            num_nodes, num_edges, adj_list, edges = input_graph_manually()
        else:
            print("ตัวเลือกไม่ถูกต้อง")
            return

        print(f"โหลดข้อมูลสำเร็จ: จำนวนจุดยอด (N) = {num_nodes}, จำนวนเส้นเชื่อม (M) = {num_edges}")
    except FileNotFoundError:
        print("ไม่พบไฟล์ที่ระบุ กรุณาตรวจสอบชื่อไฟล์")
        return
    except Exception as e:
        print(f"รูปแบบข้อมูลไม่ถูกต้อง: {e}")
        return

    while True:
        print("\nเลือกอัลกอริทึมที่ต้องการรัน:")
        print("1. Prim's Algorithm (ต้องระบุจุดยอดเริ่มต้น)")
        print("2. Kruskal's Algorithm (ไม่ต้องระบุจุดเริ่มต้น)")
        print("3. DFS และ BFS (ต้องระบุจุดยอดเริ่มต้น)")
        print("4. Dijkstra (ต้องระบุต้นทางและปลายทาง)")
        print("0. ออกจากโปรแกรม")

        choice = input("เลือกเมนู (0-4): ").strip()

        if choice == '1':
            start_node = int(input(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): "))
            mst_edges, total_weight = prim.prim_mst(num_nodes, adj_list, start_node)
            display_mst_result("Prim's Algorithm", mst_edges, total_weight)

        elif choice == '2':
            mst_edges, total_weight = kruskal.kruskal_mst(num_nodes, edges)
            display_mst_result("Kruskal's Algorithm", mst_edges, total_weight)

        elif choice == '3':
            start_node = int(input(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): "))
            if not (0 <= start_node < num_nodes):
                print("จุดยอดไม่ถูกต้อง")
                continue

            order, tree_edges = dfs_bfs.dfs(num_nodes, adj_list, start_node)
            display_search_result("DFS", order, tree_edges)

            order, tree_edges = dfs_bfs.bfs(num_nodes, adj_list, start_node)
            display_search_result("BFS", order, tree_edges)

        elif choice == '4':
            src = int(input(f"ระบุต้นทาง (0 ถึง {num_nodes - 1}): "))
            dst = int(input(f"ระบุปลายทาง (0 ถึง {num_nodes - 1}): "))
            if not (0 <= src < num_nodes and 0 <= dst < num_nodes):
                print("จุดยอดไม่ถูกต้อง")
                continue

            path, total_weight = dijkstra.dijkstra(num_nodes, adj_list, src, dst)
            display_shortest_path(src, dst, path, total_weight)

        elif choice == '0':
            print("จบการทำงานของโปรแกรม")
            break
        else:
            print("เมนูไม่ถูกต้อง กรุณาเลือกใหม่")


if __name__ == "__main__":
    main()
