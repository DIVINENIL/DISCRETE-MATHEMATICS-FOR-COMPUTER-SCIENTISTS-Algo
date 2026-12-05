# CSS113 Graph Project — DISCRETE MATHEMATICS FOR COMPUTER SCIENTISTS

โปรแกรมบรรทัดคำสั่ง (CLI) สำหรับอ่านกราฟไม่มีทิศทางที่มีน้ำหนักจากไฟล์ข้อความ
แล้วประมวลผลด้วยอัลกอริทึม 5 ตัว ได้แก่ DFS, BFS, Dijkstra, Prim และ Kruskal

## ภาษาและเวอร์ชัน

- Python 3.8 ขึ้นไป
- ใช้เฉพาะ Standard Library (ไม่ต้องติดตั้งแพ็กเกจเพิ่ม)
  - `main.py` / `prim.py` ใช้ `heapq` (Standard Library) ใน Prim
  - `dfs_bfs.py` / `dijkstra.py` เขียนโครงสร้างข้อมูลเองทั้งหมด ไม่ใช้ไลบรารี

## ไฟล์ในโปรเจกต์

| ไฟล์ | หน้าที่ |
|---|---|
| `main.py` | รับข้อมูลกราฟ แสดงเมนู และเรียกอัลกอริทึม |
| `dfs_bfs.py` | DFS และ BFS (ลำดับเยี่ยมชม + เส้นเชื่อมต้นไม้) |
| `dijkstra.py` | Dijkstra (เส้นทางสั้นสุด + น้ำหนักรวม) |
| `prim.py` | Prim's Algorithm (MST) |
| `kruskal.py` | Kruskal's Algorithm (MST) |
| `Test_Case/` | ไฟล์ข้อมูลทดสอบ 7 กรณี + ผลลัพธ์ที่คาดหวัง |

## รูปแบบข้อมูลนำเข้า

```
N M
u1 v1 w1
...
uM vM wM
```

ตัวอย่าง (`Test_Case/test1.txt`):

```
5 6
0 1 2
0 2 5
1 2 1
1 3 4
2 4 3
3 4 2
```

## วิธีรัน

```
python main.py
```

จากนั้นเลือกวิธีนำเข้าข้อมูล (ไฟล์/คีย์บอร์ด) และเลือกอัลกอริทึม

- เมนู 1 = Prim
- เมนู 2 = Kruskal
- เมนู 3 = DFS และ BFS
- เมนู 4 = Dijkstra

รันแยกไฟล์ได้เช่นกัน:

```
python dfs_bfs.py
python dijkstra.py
```

## ชุดทดสอบ

ดูรายละเอียดกรณีทดสอบและผลลัพธ์ที่คาดหวังได้ที่ [`Test_Case/README.md`](Test_Case/README.md)
