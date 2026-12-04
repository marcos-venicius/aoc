package main

import "core:os"
import "core:math"
import "core:fmt"
import "core:strings"
import rl "vendor:raylib"

W :: 420
H :: 420
R_W :: 16
R_H :: 16

Pos :: struct {
	x: int,
	y: int
}

is_square :: proc(points: [dynamic]Pos) -> bool {
	a := points[0]
	b := points[1]
	c := points[2]
	d := points[3]

	dst_ab := math.pow(f32(a.x - b.x), 2.0) + math.pow(f32(a.y - b.y), 2.0)
	dst_bc := math.pow(f32(b.x - c.x), 2.0) + math.pow(f32(b.y - c.y), 2.0)
	dst_cd := math.pow(f32(c.x - d.x), 2.0) + math.pow(f32(c.y - d.y), 2.0)
	dst_da := math.pow(f32(d.x - a.x), 2.0) + math.pow(f32(d.y - a.y), 2.0)

	return dst_ab == dst_bc && dst_bc == dst_cd && dst_cd == dst_da
}

main :: proc() {
	data, err := os.read_entire_file("test.txt", context.allocator)

	if err != nil {
		fmt.println("error: could not read file")

		return
	}

	defer delete(data, context.allocator)

	rl.InitWindow(W, H, "AOC 2026 - 03 part 02")
	rl.SetTargetFPS(60)

	board := strings.split_lines(string(data))

	b_w := len(board[0])
	b_h := len(board)

	L_GAP := W / 2 - int(b_w * R_W / 2)
	T_GAP := H / 2 - int(b_h * R_H / 2)

	selected : [dynamic]Pos

	defer delete(selected)

	for !rl.WindowShouldClose() {
		if rl.IsKeyPressed(.C) {
			clear(&selected)
		}

		if len(selected) < 4 && rl.IsMouseButtonPressed(.LEFT) {
			pos := rl.GetMousePosition()

			outer:
			for y in 0..<b_h {
				for x in 0..<b_w {
					if board[y][x] == '.' {
						continue
					}

					box := rl.Rectangle{
						x = f32(L_GAP) + f32(x * R_W),
						y = f32(T_GAP) + f32(y * R_H),
						width = R_W,
						height = R_H
					}

					if rl.CheckCollisionPointRec(pos, box) {
						append(&selected, Pos{ x = x, y = y })

						break outer
					}
				}
			}
		}

		rl.ClearBackground(rl.BLACK)

		rl.BeginDrawing()

		for y in 0..<b_h {
			for x in 0..<b_w {
				tx := i32(L_GAP + (x * R_W))
				ty := i32(T_GAP + (y * R_H))

				rl.DrawRectangle(tx - 1, ty - 1, R_W + 2, R_H + 2, rl.LIGHTGRAY)

				if board[y][x] == '.' {
					rl.DrawRectangle(tx, ty, R_W, R_H, rl.LIGHTGRAY)
				} else if board[y][x] == '#' {
					rl.DrawRectangle(tx, ty, R_W, R_H, rl.WHITE)
				}
			}
		}

		for i in 0..<len(selected) {
			p := selected[i]

			tx := i32(L_GAP + (p.x * R_W))
			ty := i32(T_GAP + (p.y * R_H))

			color := rl.MAGENTA

			rl.DrawRectangle(tx, ty, R_W, R_H, color)

			if i > 0 {
				stx := i32(L_GAP + (selected[i - 1].x * R_W) + (R_W / 2))
				sty := i32(T_GAP + (selected[i - 1].y * R_H) + (R_H / 2))
				etx := i32(L_GAP + (p.x * R_W) + (R_W / 2))
				ety := i32(T_GAP + (p.y * R_H) + (R_H / 2))

				rl.DrawLine(
					stx,
					sty,
					etx,
					ety,
					rl.MAGENTA
				)
			}

			if i > 0 && len(selected) == 4 && i == len(selected) - 1 {
				stx := i32(L_GAP + (p.x * R_W) + (R_W / 2))
				sty := i32(T_GAP + (p.y * R_H) + (R_H / 2))
				etx := i32(L_GAP + (selected[0].x * R_W) + (R_W / 2))
				ety := i32(T_GAP + (selected[0].y * R_H) + (R_H / 2))

				rl.DrawLine(
					stx,
					sty,
					etx,
					ety,
					rl.MAGENTA
				)
			}
		}

		if len(selected) == 4 {
			if is_square(selected) {
				rl.DrawRectangle(W / 2 - R_W, H - R_H * 2, R_W, R_H, rl.GREEN)
			} else {
				rl.DrawRectangle(W / 2 - R_W, H - R_H * 2, R_W, R_H, rl.RED)
			}
		}

		rl.EndDrawing()
	}

	defer rl.CloseWindow()
}
