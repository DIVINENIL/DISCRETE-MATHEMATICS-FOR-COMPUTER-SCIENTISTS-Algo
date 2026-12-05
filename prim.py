"""
    ฟังก์ชัน Prim's Algorithm สำหรับหา Minimum Spanning Tree (MST)
    
    พารามิเตอร์:
        num_vertices (int): จำนวนจุดยอด (N)
        adj_list (dict): กราฟในรูปแบบ Adjacency List เช่น {u: [(weight, v), ...]}
        start_vertex (int/str): จุดยอดเริ่มต้นตามที่ผู้ใช้กำหนด
        
    คืนค่า:
        mst_edges (list): รายการเส้นเชื่อมใน MST ในรูปแบบ (u, v, weight)
        total_weight (int/float): น้ำหนักรวมของ MST
"""

import heapq

def prim_mst(num_vertices, adj_list, start_vertex):

    mst_edges = []
    total_weight = 0
    visited = set()
    
    # Priority Queue เก็บ tuple: (weight, u, v) 
    # โดย u คือจุดที่อยู่ใน MST แล้ว และ v คือจุดถัดไปที่กำลังจะเชื่อม
    min_heap = []
    
    # เริ่มต้นจาก start_vertex
    visited.add(start_vertex)
    for weight, neighbor in adj_list.get(start_vertex, []):
        heapq.heappush(min_heap, (weight, start_vertex, neighbor))
        
    # วนลูปจนกว่าเส้นเชื่อมจะครบ N - 1 เส้น หรือไม่มีเส้นเชื่อมให้พิจารณาต่อ
    while min_heap and len(mst_edges) < num_vertices - 1:
        weight, u, v = heapq.heappop(min_heap)
        
        # ข้ามเส้นเชื่อมที่ทำให้เกิดวงจร (cycle)
        if v in visited:
            continue
            
        # เลือกเส้นเชื่อมนี้เข้า MST
        visited.add(v)
        mst_edges.append((u, v, weight))
        total_weight += weight
        
        # เพิ่มเส้นเชื่อมใหม่ที่เชื่อมต่อกับจุด v เข้าสู่ min_heap
        for next_weight, neighbor in adj_list.get(v, []):
            if neighbor not in visited:
                heapq.heappush(min_heap, (next_weight, v, neighbor))
                
    return mst_edges, total_weight