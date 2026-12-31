# Grid layout calculator for web and print design.
import math

def column_width(container, columns, gutter, margin=0):
    usable = container - 2 * margin - (columns - 1) * gutter
    if usable <= 0:
        raise ValueError("container too small for margins and gutters")
    return usable / columns

def span_width(container, columns, gutter, span, margin=0):
    if not 1 <= span <= columns:
        raise ValueError("span must be within the column count")
    col = column_width(container, columns, gutter, margin)
    return span * col + (span - 1) * gutter

def grid_positions(container, columns, gutter, margin=0):
    col = column_width(container, columns, gutter, margin)
    return [(round(margin + i * (col + gutter), 2),
             round(margin + i * (col + gutter) + col, 2)) for i in range(columns)]

def fits(container, columns, gutter, margin=0, min_column=40):
    try:
        return column_width(container, columns, gutter, margin) >= min_column
    except ValueError:
        return False

def suggest_columns(container):
    if container < 600:
        return 4
    if container < 900:
        return 8
    return 12

def layout_report(container, gutter=24, margin=24):
    columns = suggest_columns(container)
    col = column_width(container, columns, gutter, margin)
    print(f"\nContainer {container}px: {columns} columns, gutter {gutter}px, margin {margin}px")
    print(f"  Column width: {col:.2f}px")
    for span in sorted({1, columns // 4, columns // 3, columns // 2, columns}):
        if span >= 1:
            width = span_width(container, columns, gutter, span, margin)
            pct = width / container * 100
            print(f"  Span {span:>2}: {width:7.2f}px  ({pct:.1f}% of container)")
    return columns, col

def css_grid(container, gutter=24, margin=24):
    columns = suggest_columns(container)
    return (f".grid {{ max-width: {container}px; margin: 0 auto; "
            f"padding: 0 {margin}px; display: grid; "
            f"grid-template-columns: repeat({columns}, 1fr); gap: {gutter}px; }}")

def main():
    print("DesignLab Grid Layout Calculator")
    for width in (375, 768, 1024, 1440):
        layout_report(width)
        print(" ", css_grid(width))
    print("\nColumn start/end positions at 1200px:")
    for i, (start, end) in enumerate(grid_positions(1200, 12, 24, 24), 1):
        print(f"  col {i:>2}: {start:7.2f} -> {end:7.2f}")
    print("\n12 columns fit at 375px?", fits(375, 12, 24, 24))

if __name__ == "__main__":
    main()
