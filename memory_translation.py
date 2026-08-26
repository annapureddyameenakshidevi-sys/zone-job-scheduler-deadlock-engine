PAGE_SIZE = 1024
PAGE_TABLE = {0: 5, 1: 2, 2: 9, 3: 1}
SEGMENT_TABLE = {0: (1000, 400), 1: (2200, 300), 2: (500, 150)}

def translate_page(address):
    page = address // PAGE_SIZE
    offset = address % PAGE_SIZE
    if page not in PAGE_TABLE:
        return None, f"PAGE FAULT: page {page} is not in PAGE_TABLE"
    physical = PAGE_TABLE[page] * PAGE_SIZE + offset
    return physical, f"page={page}, offset={offset}"

def translate_segment(segment, offset):
    base, limit = SEGMENT_TABLE[segment]
    if offset >= limit:
        return None, f"SEGMENTATION FAULT: offset {offset} >= limit {limit}"
    return base + offset, f"base={base}, limit={limit}"

if __name__ == "__main__":
    print("Paging translations:")
    for address in (260, 1500, 3000, 5000):
        physical, detail = translate_page(address)
        print(address, "->", physical if physical is not None else detail)

    print("\nSegmentation translations:")
    for pair in ((0, 150), (2, 100), (1, 350)):
        physical, detail = translate_segment(*pair)
        print(pair, "->", physical if physical is not None else detail)
