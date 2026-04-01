#!/usr/bin/env python3
# 15-puzzle sederhana untuk terminal (WASD untuk bergerak)
# Cara pakai:
# 1) di Termux: pkg install python
# 2) simpan file ini sebagai puzzle.py
# 3) jalankan: python3 puzzle.py
# Tombol: w=atas, s=bawah, a=kiri, d=kanan, r=acak ulang, q=keluar

import random
import time
import os
import sys

SIZE = 4  # 4x4

def clear():
    os.system('clear' if os.name != 'nt' else 'cls')

def make_solved():
    return list(range(1, SIZE*SIZE)) + [0]

def index_to_rc(idx):
    return divmod(idx, SIZE)

def rc_to_index(r, c):
    return r*SIZE + c

def neighbors(idx):
    r, c = index_to_rc(idx)
    res = []
    if r > 0: res.append(rc_to_index(r-1, c))
    if r < SIZE-1: res.append(rc_to_index(r+1, c))
    if c > 0: res.append(rc_to_index(r, c-1))
    if c < SIZE-1: res.append(rc_to_index(r, c+1))
    return res

def shuffle_board(board, moves=200):
    b = board[:]
    blank = b.index(0)
    for _ in range(moves):
        nb = neighbors(blank)
        target = random.choice(nb)
        b[blank], b[target] = b[target], b[blank]
        blank = target
    return b

def is_solved(board):
    return board == make_solved()

def print_board(board, moves_count, elapsed):
    clear()
    print("15-Puzzle (4x4) — WASD untuk gerak, r = acak ulang, q = keluar")
    print("Moves:", moves_count, " Time:", int(elapsed), "s\n")
    for r in range(SIZE):
        row = board[r*SIZE:(r+1)*SIZE]
        line = ""
        for v in row:
            if v == 0:
                line += "   ."
            else:
                line += f"{v:4d}"
        print(line)
    print("\nMasukkan (w/a/s/d/r/q) lalu Enter:")

def move(board, direction):
    b = board[:]
    blank = b.index(0)
    r, c = index_to_rc(blank)
    target = None
    if direction == 'w':  # up -> blank moves up (so tile below blank moves up)
        if r < SIZE-1: target = rc_to_index(r+1, c)
    elif direction == 's':  # down
        if r > 0: target = rc_to_index(r-1, c)
    elif direction == 'a':  # left
        if c < SIZE-1: target = rc_to_index(r, c+1)
    elif direction == 'd':  # right
        if c > 0: target = rc_to_index(r, c-1)
    if target is not None:
        b[blank], b[target] = b[target], b[blank]
    return b, target is not None

def main():
    board = shuffle_board(make_solved(), moves=300)
    moves_count = 0
    start = time.time()
    while True:
        elapsed = time.time() - start
        print_board(board, moves_count, elapsed)
        if is_solved(board):
            print("\nSelamat! Puzzle terselesaikan dalam", moves_count, "gerakan dan", int(elapsed), "detik.")
            print("Ketik r untuk bermain lagi, atau q untuk keluar.")
            cmd = input().strip().lower()
            if cmd == 'r':
                board = shuffle_board(make_solved(), moves=300)
                moves_count = 0
                start = time.time()
                continue
            else:
                print("Terima kasih sudah bermain.")
                break
        cmd = input().strip().lower()
        if not cmd:
            continue
        if cmd == 'q':
            print("Keluar. Terima kasih.")
            break
        if cmd == 'r':
            board = shuffle_board(make_solved(), moves=300)
            moves_count = 0
            start = time.time()
            continue
        key = cmd[0]
        if key in ('w','a','s','d'):
            new_board, moved = move(board, key)
            if moved:
                board = new_board
                moves_count += 1
            else:
                print("Gerakan tidak mungkin. Tekan Enter untuk lanjut.")
                input()
        else:
            print("Perintah tidak dikenal. Gunakan w/a/s/d/r/q. Tekan Enter.")
            input()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\nKeluar. Sampai jumpa.")
        sys.exit(0)
