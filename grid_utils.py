def get_neighbors(row, col, rows, cols):
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            neighbor_row = row + dr
            neighbor_col = col + dc

            if ((dr == 0 and dc == 0)
                or not (0 <= neighbor_row < rows and 0 <= neighbor_col < cols)
            ):
                continue

            yield neighbor_row, neighbor_col