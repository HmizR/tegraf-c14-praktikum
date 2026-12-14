"""
Praktikum 1 - Largest Monotonically Increasing Subsequence (LIS) dengan Tree.

Ide tree:
  - Root (virtual) punya anak berupa setiap elemen deret sebagai titik awal.
  - Anak dari sebuah node (elemen ke-i) adalah semua elemen ke-j (j > i)
    yang nilainya lebih besar dari elemen ke-i.
  - Setiap jalur root -> node adalah satu subsequence yang increasing.
  - Jalur terpanjang = LIS.

Jalankan:  python app.py   lalu buka http://127.0.0.1:5000
"""
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MAX_N = 15          # batas panjang deret agar tree tidak meledak
MAX_NODES = 6000    # batas jumlah node


class TooLarge(Exception):
    pass


def build_tree(seq, strict=True):
    """Bangun tree semua increasing subsequence. ID node = urutan pembentukan (preorder)."""
    counter = [0]

    def ok(a, b):
        return b > a if strict else b >= a

    def make(i, parent_id, depth):
        counter[0] += 1
        if counter[0] > MAX_NODES:
            raise TooLarge()
        node = {"id": counter[0], "value": seq[i], "index": i,
                "parent": parent_id, "depth": depth, "children": []}
        for j in range(i + 1, len(seq)):
            if ok(seq[i], seq[j]):
                node["children"].append(make(j, node["id"], depth + 1))
        return node

    root = {"id": 0, "value": None, "index": -1, "parent": None, "depth": 0, "children": []}
    for i in range(len(seq)):
        root["children"].append(make(i, 0, 1))
    return root


def find_longest_paths(root):
    """DFS: cari kedalaman maksimum dan semua jalur (list id node) dengan panjang itu."""
    best = {"len": 0, "paths": []}

    def dfs(node, path):
        if node["id"] != 0:
            path.append(node)
        if not node["children"]:
            L = len(path)
            if L > best["len"]:
                best["len"], best["paths"] = L, [list(path)]
            elif L == best["len"] and L > 0:
                best["paths"].append(list(path))
        for ch in node["children"]:
            dfs(ch, path)
        if node["id"] != 0:
            path.pop()

    dfs(root, [])
    return best


def dp_lengths(seq, strict=True):
    """Pembanding O(n^2): panjang LIS yang berakhir di tiap indeks (untuk verifikasi)."""
    dp = [1] * len(seq)
    for j in range(len(seq)):
        for i in range(j):
            if (seq[i] < seq[j]) if strict else (seq[i] <= seq[j]):
                dp[j] = max(dp[j], dp[i] + 1)
    return dp


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/solve", methods=["POST"])
def solve():
    data = request.get_json(silent=True) or {}
    raw = data.get("numbers", "")
    strict = bool(data.get("strict", True))
    try:
        seq = [int(x) for x in str(raw).replace(";", ",").replace(" ", ",").split(",") if x.strip() != ""]
    except ValueError:
        return jsonify(error="Input harus berupa bilangan bulat dipisah koma, contoh: 4, 1, 13, 7"), 400
    if not seq:
        return jsonify(error="Masukkan minimal satu bilangan."), 400
    if len(seq) > MAX_N:
        return jsonify(error=f"Maksimal {MAX_N} bilangan agar tree tetap terbaca."), 400

    try:
        root = build_tree(seq, strict)
    except TooLarge:
        return jsonify(error="Tree terlalu besar untuk ditampilkan. Coba deret yang lebih pendek."), 400

    best = find_longest_paths(root)
    dp = dp_lengths(seq, strict)
    return jsonify(
        sequence=seq,
        tree=root,
        length=best["len"],
        lis=[{"ids": [n["id"] for n in p], "values": [n["value"] for n in p]} for p in best["paths"]],
        dp=dp,
        node_count=sum(1 for _ in _walk(root)) - 1,
        dp_check=(max(dp) == best["len"]),
    )


def _walk(n):
    yield n
    for c in n["children"]:
        yield from _walk(c)


if __name__ == "__main__":
    app.run(debug=True)
