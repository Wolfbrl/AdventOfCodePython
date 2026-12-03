import math
def read_and_preprocess_ids(input_file: str) -> list:
    reader = open(input_file) # we read from a text file, each ID separated by a newline
    input = reader.read()
    reader.close()
    input_ids = input.split("\n") # map the string to an array of IDS
    return input_ids

def get_top_and_bottom_3_ids(input_arr: list) -> tuple:
    freq = {} # we make a frequency table of the IDS
    for elem in input_arr:
        if elem not in freq:
            freq[elem] = 1
        else:
            freq[elem] = freq[elem] + 1

    keys_values_sorted = sorted(freq.items(), key=lambda item: item[1],reverse=True)
    # this sorts the frequency table DESC, we use freq.items() so we still have access to both key and value 

    top_3_keys_values = keys_values_sorted[0:3]
    bottom_3_keys_values = keys_values_sorted[-3:] # to grab the last N values of a list: use [-N:]

    # now we only grab the sorted keys = IDS, and convert them to integers so we can use multiplication later
    top_3_ids = [int(elem[0]) for elem in top_3_keys_values] 
    bottom_3_ids = [int(elem[0]) for elem in bottom_3_keys_values]
    
    return (top_3_ids,bottom_3_ids) # return as tuple, could also return as dict to improve readability

def main() -> None:
    input_ids = read_and_preprocess_ids("input.txt")
    top_3_top_bottom_ids = get_top_and_bottom_3_ids(input_ids)

    product_top_3_ids = math.prod(top_3_top_bottom_ids[0])
    product_bottom_3_ids = math.prod(top_3_top_bottom_ids[1])

    print(f"product of top 3 IDS (part 1): {product_top_3_ids}")
    print(f"product of bottom 3 IDS (part 2): {product_bottom_3_ids}")

if __name__ == "__main__":
    main()