"""The five sheets of "Shadowboxing" as data: the clues we read off the paper, and our solutions of sheets 1 to 4.

The puzzle itself is at https://www.janestreet.com/puzzles/shadowboxing-index/
"""

# Sheet 1 (blue): 24 outlined regions, one letter per region
REGIONS = """
ABBBBBCCCCDDDDDEE
AAAABBBCCFFDDDDEE
GABBBCCCFFFFFDDED
GBBBCCCFFFFFHDDED
GBBGGIIIIFFHHHDDD
GBGGJIKKILHHHHMDD
GGGJJIKKILLHHMMMD
NNNNJIKKIOLLMMMMM
NPPNJIIIIOOLLMMMQ
NPPNJIRRIOOOLLMQQ
NPPNJIRRISTOOLQQQ
NPPNJIRRISTUUQQQQ
NNNNJIIIISTTUUQQQ
VVVNJSSSSSSTTUUQQ
VVVNJSSSSWTTUUXXQ
VVVNWSSSWWWTTUUXX
NNNNWWWWWWWWTTUXX
""".split()

# Sheet 2 (green): product clues
PRODUCTS = """
 .  . 30  .  . 21  .  .  .  .  .  .  .
 .  3  .  .  .  .  .  .  .  .  .  .  .
 .  1  .  .  .  .  . 75  .  . 84  .  .
 .  .  6  .  .  .  .  .  .  .  .  2  .
 .  .  .  .  .  .  .  .  2  .  .  .  .
 .  .  . 10  .  .  .  .  .  . 24  .  .
 .  .  . 12  .  .  4  .  .  4  .  .  .
 .  .  2  .  .  .  .  .  .  5  .  .  .
 .  .  .  . 12  .  .  .  .  .  .  .  .
 . 45  .  .  .  .  .  .  .  .  7  .  .
 .  .  7  .  . 16  .  .  .  .  .  2  .
 .  .  .  .  .  .  .  .  .  .  .  4  .
 .  .  .  .  .  .  . 72  .  .  9  .  .
"""

# Sheet 3 (pink): region sizes
SIZES = """
 .  8  .  8  .  .  1  . 16  .  .  .
 .  .  4  .  .  4  .  3  .  .  .  .
 .  4  . 11  .  .  .  .  .  .  .  7
 4  .  .  .  .  .  .  .  .  . 16  .
 .  .  .  . 20  .  .  .  .  .  .  .
 .  .  .  .  .  .  .  .  .  6  .  7
 9  . 20  .  .  .  .  .  .  .  .  .
 .  .  .  .  .  .  .  8  .  .  .  .
 .  1  .  .  .  .  .  .  .  .  .  8
 3  .  .  .  .  .  .  .  4  .  3  .
 .  .  .  .  8  .  9  .  .  1  .  .
 .  .  .  7  .  7  .  .  3  .  8  .
"""

# Sheet 4 (orange): U D L R = arrows; a number alone = plain clue, o = grey circle, s = grey square
BOX = """
   D    .    .    .   DR    .    .   DR    .    4    .    .    3    .    .    L
   .   o2    .    .    .    .    .    .    .    .   UD    .    .    L    .    .
   .    .   LD    .    .   DR    .    .    .    .    .    .   s2    .    .    L
   3    .    .    .  LRD    .    .    .  LRD    .    .    .    .    .    .    .
   .    .   UR    .    .    .    .   s5    .    .    .    .   LR    .   LD    .
   .    .    .    U    .    4    .    .    .    .    9    .    .    .    .    .
   .   s5    .    .    .    .  UDR    .    6    .    .    .    .    .    .    .
   R    .    .    .    .    3    .    .    .   s8    .    .   DR    .  UDL    .
   .  UDR    .  UDL    .    .    8    .    .    .   o4    .    .    .    .    2
   .    .    .    .    .    .    .   s7    .   UL    .    .    .    .    U    .
   .    .    .    .    .   UD    .    .    .    .   s3    .   o3    .    .    .
   .   s7    . UDLR    .    .    .    .    2    .    .    .    .   UL    .    .
   .    .    .    .    .    .    .    L    .    .    .   LD    .    .    .    U
 UDR    .    .    6    .    .    .    .    .    .   o5    .    .    L    .    .
   .    .  LRU    .    .   UL    .    .    .    .    .    .    .    .    L    .
   3    .    .    2    .    .   UL    .    R    .    .   s4    .    .    .    L
"""

# Sheet 5 (yellow): - horizontal bar, | vertical bar, # square, . dot, h hyphen, , comma, p full stop, _ empty
FIFTH = """
 -  _  _  -  7  |  _  .  _  -  8
 _  -  _  _  _  -  _  -  _  1  _
 _  _  .  _  -  -  _  _  -  #  _
 _  _  #  |  _  _  |  _  |  |  _
 _  -  _  _  .  9  _  _  _  h  _
21  _  _  _  #  .  |  |  _  _  _
 _  _  -  _  _  7  |  _  -  -  _
 _  |  _  _  _  -  _  #  _  _  |
 _  #  ,  _  _  .  _  _  |  _  _
 _  3  _  _  _  -  _  _  _  -  _
20  |  _  .  -  -  |  _  _  _  p
"""

SOLUTIONS = {
    1: '''
##........##...##
#####.#####...###
.##.####..#.#.##.
....#.....#.#..#.
..###.....######.
#...#.##.##...#..
########.###..##.
.#...###.###..##.
.#.............#.
.##..###.###...#.
.##..###.########
..#...##.##.#...#
.######.....###..
.#..#.#.....#....
.##.#.#..####.##.
###...#####.#####
##...##........##
'''.split(),
    2: '''
..###########
.####.#.....#
.##.#########
..###.##.####
.#.#...####.#
.#.##.##.####
.#.##.##.##.#
.####.##.##.#
.#.####...#.#
.####.##.###.
.#########.##
.#.....#.####
.###########.
'''.split(),
    3: '''
......#....#
..####.#...#
##.....#...#
##.....#...#
..#####.##.#
..#####.##.#
..#####.##.#
..#####...#.
.#.....##.#.
#.####.##.#.
#.####...#..
#.....###...
'''.split(),
    4: '''
........#####...
.#....###...#...
.#....#...#.#...
####.###.##.....
...#########.#..
.#...#...###.##.
.##.....####.###
.###.#.###...#..
..#..###########
.########...#...
.##.....#.###...
##...##.#.#.....
###.###...#.....
.####.....##....
##.#......###...
#..#.......#....
'''.split(),
}


def numbers(text):
    """{(row, column): number} for the number clues of a sheet."""
    return {(r, c): int(v) for r, line in enumerate(text.split('\n')[1:-1]) for c, v in enumerate(line.split()) if v != '.'}


def cells(text):
    return [line.split() for line in text.strip().split('\n')]
