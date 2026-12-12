def pt1(barcodes: list) -> int:
    total_instructions = 0

    for barcode in barcodes:
        total_instructions += len(minimum_barcode(barcode))

    return total_instructions


def minimum_barcode(barcode: str) -> str:
    stripped = barcode.rstrip('?')
    if len(stripped) == 0:
        return '?'  # Barcode was all '?'s

    min_chars = set(stripped)
    min_chars.discard('?')
    if len(min_chars) == 1:
        return min_chars.pop()  # Barcode was all '?'s and one instruction

    min_sub_len = max(len(min_chars), 1)
    length = len(stripped)
    indexable_barcode = 2 * barcode

    for sub_len in range(min_sub_len, length):
        for sub_start in range(length):
            try_code = indexable_barcode[sub_start : sub_start + sub_len]
            shortcode = validate_shortcode(barcode, try_code)
            if shortcode is not None:
                return shortcode

    return stripped


def validate_shortcode(original: str, shortcode: str) -> str:
    short_length = len(shortcode)
    code_array = list(shortcode)

    for idx, orig_char in enumerate(original):
        if orig_char == '?':  # Matches any code, don't bother checking
            continue

        short_char = code_array[idx % short_length]
        if short_char == '?':
            code_array[idx % short_length] = orig_char
        elif short_char != orig_char:
            return None

    return ''.join(code_array)


def pt2(barcodes: list) -> int:
    long_barcode = ''.join(barcodes)
    return len(minimum_barcode(long_barcode))


def run(part: str = 'both', prod: bool = False) -> None:
    from pathlib import Path

    data_dir = Path(__file__).parent
    if prod:
        files = [data_dir / 'input.txt']
    else:
        files = data_dir.glob('example[0-9].txt')

    print('-------------------------')
    print('Day 04:')

    barcodes = []
    for file in files:
        with open(file) as infile:
            for line in infile:
                barcodes.append(line.strip())

    if part != 'pt2':
        print(pt1(barcodes))  # 8066
    if part != 'pt1':
        print(pt2(barcodes))
