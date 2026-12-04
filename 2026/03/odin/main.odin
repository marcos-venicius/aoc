package main

import "core:os"
import "core:fmt"
import "core:strings"
import rl "vendor:raylib"

W :: 420
H :: 420
R_W :: 24
R_H :: 24
LINE_COLORS := []rl.Color{rl.WHITE, rl.SKYBLUE, rl.YELLOW, rl.GREEN, rl.RED, rl.ORANGE}
CIRCLE_RADIUS :: 4

Pos :: struct {
	x: int,
	y: int
}

Mode :: enum {
	STALE,
	SELECTED,
	ANIM
}

State :: enum {
	STALE,
	FOUND,
	NOT_FOUND
}

get_next_vertice :: proc(a, b: Pos) -> Pos {
	x := a.x - b.x
	y := a.y - b.y

	return Pos{
		x = b.x + y,
		y = b.y - x
	}
}

is_filled :: proc(board: ^[]string, pos: Pos) -> bool {
	if pos.x < 0 || pos.x >= len(board[0]) do return false
	if pos.y < 0 || pos.y >= len(board) do return false
	return board[pos.y][pos.x] == '#'
}

cell_center :: proc(p: Pos, l_gap, t_gap: int) -> rl.Vector2 {
	return rl.Vector2{
		f32(l_gap + p.x * R_W + R_W / 2),
		f32(t_gap + p.y * R_H + R_H / 2),
	}
}

find_squares_from_pos :: proc(board: ^[]string, pos: Pos) -> [dynamic][4]Pos {
	squares : [dynamic][4]Pos

	if !is_filled(board, pos) do return squares

	for y in 0..<len(board) {
		for x in 0..<len(board[0]) {
			if (pos.x == x && pos.y == y) || board[y][x] != '#' do continue

			b := Pos { x, y }

			c := get_next_vertice(pos, b)

			if !is_filled(board, c) do continue

			d := get_next_vertice(b, c)

			if !is_filled(board, d) do continue

			append(&squares, [4]Pos{pos, b, c, d})
		}
	}

	return squares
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

	squares : [dynamic][4]Pos
	mode : Mode = .STALE
	state : State = .STALE
	gx := 0
	gy := 0

	time := rl.GetTime()

	defer delete(squares)

	for !rl.WindowShouldClose() {
		if rl.IsKeyPressed(.Q) do break

		if rl.IsKeyPressed(.A) {
			gx = 0
			gy = 0

			mode = .ANIM if mode != .ANIM else .STALE
			time = rl.GetTime()

			if mode == .ANIM {
				delete(squares)

				squares = find_squares_from_pos(&board, Pos{ gx, gy })
			} else {
				clear(&squares)
			}
		}

		if mode != .ANIM && rl.IsKeyPressed(.C) {
			clear(&squares)
			mode = .STALE
			state = .STALE
		}

		if mode != .ANIM && rl.IsMouseButtonPressed(.LEFT) {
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
						gx = x
						gy = y
						mode = .SELECTED

						delete(squares)

						squares = find_squares_from_pos(&board, Pos{ x, y })

						if len(squares) == 0 {
							state = .NOT_FOUND
						} else {
							state = .FOUND
						}

						time = rl.GetTime()

						break outer
					}
				}
			}
		}

		delta := rl.GetTime() - time

		if ((mode == .ANIM && delta >= 0.3) || (mode != .ANIM && delta >= 2)) && (mode == .ANIM || state == .NOT_FOUND) {
			state = .STALE

			tx := 0
			ty := 0

			if mode == .ANIM {
				if gx >= b_w - 1 {
					tx = 0
					ty = gy + 1
				} else {
					tx = gx + 1
					ty = gy
				}

				if ty >= b_h {
					mode = .STALE
					clear(&squares)
				} else {
					gx = tx
					gy = ty
				}
			}

			if mode == .ANIM {
				delete(squares)
				squares = find_squares_from_pos(&board, Pos{ gx, gy })
			}
			
			time = rl.GetTime()
		}

		rl.BeginDrawing()
		rl.ClearBackground(rl.BLACK)

		for y in 0..<b_h {
			for x in 0..<b_w {
				tx := i32(L_GAP + (x * R_W))
				ty := i32(T_GAP + (y * R_H))

				color := rl.DARKGREEN if board[y][x] == '#' else rl.BROWN

				rl.DrawRectangle(tx, ty, R_W - 2, R_H - 2, color)
			}
		}

		if mode == .ANIM || mode == .SELECTED {
			c := cell_center(Pos{gx, gy}, L_GAP, T_GAP)

			rl.DrawCircleV(c, CIRCLE_RADIUS, rl.GREEN)
		}

		for i in 0..<len(squares) {
			square := squares[i]

			for j in 0..<len(square) {
				a := cell_center(square[j], L_GAP, T_GAP)
				b := cell_center(square[(j + 1) % len(square)], L_GAP, T_GAP)

				rl.DrawLineEx(a, b, 2, LINE_COLORS[i % len(LINE_COLORS)])
			}
		}

		if state == .FOUND {
			rl.DrawRectangle(0, H - R_H * 2, W, R_H, rl.GREEN)
		} else if state == .NOT_FOUND {
			rl.DrawRectangle(0, H - R_H * 2, W, R_H, rl.RED)
		}

		rl.EndDrawing()
	}

	defer rl.CloseWindow()
}
