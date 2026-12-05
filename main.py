import kruskal
import prim

# ==========================================
# 1. ส่วนรับข้อมูล (Input)
# ==========================================
def load_graph_from_file(filename):
    """อ่านข้อมูลกราฟไม่มีทิศทางที่มีน้ำหนักจากไฟล์ข้อความ (.txt)"""
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        raise ValueError("ไฟล์ข้อมูลว่างเปล่า")

    # บรรทัดแรก: N (จำนวนจุดยอด) และ M (จำนวนเส้นเชื่อม)
    first_line = lines[0].split()
    num_nodes = int(first_line[0])
    num_edges = int(first_line[1])

    # สร้างโครงสร้างกราฟทั้งแบบ Adjacency List (สำหรับ Prim) และ Edge List (สำหรับ Kruskal)
    adj = {i: [] for i in range(num_nodes)}
    edges = []

    # อ่านข้อมูลเส้นเชื่อม M บรรทัดถัดไป (u v w)
    for i in range(1, num_edges + 1):
        u, v, w = map(int, lines[i].split())
        # กราฟไม่มีทิศทาง (Undirected) จึงเชื่อมทั้งไปและกลับ
        adj[u].append((v, w))
        adj[v].append((u, w))
        edges.append((u, v, w))

    return num_nodes, num_edges, adj, edges


# ==========================================
# 2. ส่วนแสดงผล (Output)
# ==========================================
def display_mst_result(algo_name, mst_edges, total_weight):
    print(f"\n--- ผลลัพธ์ของ {algo_name} ---")
    print("เส้นเชื่อมของ MST ที่เลือก:")
    for u, v, w in mst_edges:
        print(f"  ({u}, {v}) น้ำหนัก = {w}")
    print(f"น้ำหนักรวมของ MST = {total_weight}")


# ==========================================
# 3. ส่วนควบคุมการทำงานหลักและเมนู (Main)
# ==========================================
def main():
    print("=== โปรแกรมประมวลผลกราฟ CSS113 ===")
    filename = input("ระบุชื่อไฟล์ข้อมูลกราฟ (เช่น test1.txt): ").strip()

    try:
        num_nodes, num_edges, adj, edges = load_graph_from_file(filename)
        print(f"โหลดข้อมูลสำเร็จ: จำนวนจุดยอด (N) = {num_nodes}, จำนวนเส้นเชื่อม (M) = {num_edges}")
    except FileNotFoundError:
        print(f"ไม่พบไฟล์ '{filename}' กรุณาตรวจสอบชื่อไฟล์และตำแหน่งที่เก็บ")
        return
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอ่านไฟล์: {e}")
        return

    while True:
        print("\nเลือกอัลกอริทึมที่ต้องการรัน:")
        print("1. Prim's Algorithm (ต้องระบุจุดยอดเริ่มต้น)")
        print("2. Kruskal's Algorithm (ไม่ต้องระบุจุดเริ่มต้น)")
        print("0. ออกจากโปรแกรม")

        choice = input("เลือกเมนู (0-2): ").strip()

        if choice == '1':
            start_node = int(input(f"ระบุจุดยอดเริ่มต้น (0 ถึง {num_nodes - 1}): "))
            # เรียกใช้ฟังก์ชันจากไฟล์ prim.py (ปรับชื่อฟังก์ชันและพารามิเตอร์ให้ตรงกับไฟล์ของเพื่อน)
            mst_edges, total_weight = prim.prim(num_nodes, adj, start_node)
            display_mst_result("Prim's Algorithm", mst_edges, total_weight)

        elif choice == '2':
            # เรียกใช้ฟังก์ชันจากไฟล์ kruskal.py (ปรับชื่อฟังก์ชันและพารามิเตอร์ให้ตรงกับไฟล์ของเพื่อน)
            mst_edges, total_weight = kruskal.kruskal(num_nodes, edges)
            display_mst_result("Kruskal's Algorithm", mst_edges, total_weight)

        elif choice == '0':
            print("จบการทำงานของโปรแกรม")
            break
        else:
            print("เมนูไม่ถูกต้อง กรุณาเลือกใหม่")


if __name__ == "__main__":
    main()
