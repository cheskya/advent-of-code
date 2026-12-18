# put input into a 2D array first
# grid[row][col]

input_file = "input.txt"
grid = []
total_squares = 0

with open(input_file, "r", encoding="utf-8") as file:
    for line in file:
      print(line)
      grid.append(list(line.strip()))

# print(grid)

# steps:
# - for each row, check left to right.
# - check for a hashtag. if you find one, mark it as the upper left corner of a square
# - starting from the end, look for another hashtag. if you find it, mark it as the upper right corner of the square.
# - if you don't find one, move to the left and keep looking. abort if you don't see any, then move right again.
# - if you find an upper right corner, look immediately for the lower left and right corner. if they don't exist, you have no square. abort and move right again.

# this might be long... O(n^3) 

# per row
for i in range(0, len(grid)):
  # per column
  for j in range(0, len(grid[i])):
    # start of the process
    # begins once you find a hashtag in the row
    if (grid[i][j] == "#"):
      # loop thru the entire row to look for another hashtag in the row
      # at the beginning: start from the end, up until right before the left corner you're checking
      # later hashtags: start from where you last checked, up until right before the left corner you're checking
      print(f"found a hastag at row: {i}, col: {j}")
      search_end = len(grid[i]) - 1
      print(f"square size: {search_end}")
      for k in range(search_end, j, -1):
        if (grid[i][k] == "#"):
          # if it exists, get its index and look for the next two hashtags
          # to get those other two hashtags (corners) you need to know the size of the square
          # this is where search_end comes in
          square_size = search_end - j
          # if they both exist, then add to the count of total squares
          # square_end can overflow (can be larger than the amount of rows being checked)
          # so check for length first
          if i + square_size < len(grid):
            if (grid[i + square_size][j] ==  "#") and (grid[i + square_size][k] == "#"):
              print(f"found a square at col {k}")
              total_squares += 1
        search_end -= 1
        print(f"square size: {search_end}")
  pass

print(f"total squares: {total_squares }")