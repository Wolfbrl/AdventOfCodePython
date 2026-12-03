import numpy as np
def get_and_process_map(file_name):
    reader = open(file_name) 
    input = reader.read().replace("\n","")
    n = int(np.sqrt(len(input)))
    reader.close()
    map = np.array(list(input)).reshape((n,n))
    return map

def is_tree(r,c,map):
    if r >= np.shape(map)[0] or r < 0:
        return False
    if c >= np.shape(map)[1] or c < 0:
        return False
    return bool(map[r,c])

def get_trees(map):
    trees = []
    for row_idx in range(np.shape(map)[0]):
        for col_idx in range(np.shape(map)[1]):
            if is_tree(row_idx,col_idx,map):
                trees.append((row_idx,col_idx))
    return trees
                

def find_squares(map):
    rotated_squares = 0
    squares = 0
    trees = get_trees(map)
    print(trees)
    for i in range(len(trees)):
        A = trees[i]
        for j in range(i+1,len(trees)):
            B = trees[j]
            dr = B[0] - A[0] 
            dc = B[1] - A[1]
            if dc <= 0:
                continue
            v = (dr,dc)
            C = (B[0] + dc, B[1] + (-dr))
            if is_tree(C[0],C[1],map):
                D = (A[0] + dc, A[1] + (-dr))
                if is_tree(D[0],D[1],map):
                    rotated_squares += 1
                    if dr == 0:
                        squares += 1
    return (squares, rotated_squares)

    


def main():
    map = get_and_process_map('input.txt')
    map = (map=="#")
    (part1_squares, part2_rotated_squares) = find_squares(map)
    print(f"total squares (part 1): {part1_squares}")
    print(f"total squares (part 2): {part2_rotated_squares}")
    



if __name__ == "__main__":
    main()
    