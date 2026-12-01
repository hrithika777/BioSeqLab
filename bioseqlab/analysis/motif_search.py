def compute_lps(pattern):
    lps = [0] * len(pattern)

    matched_prefix_length = 0
    current_position = 1

    while current_position < len(pattern):
        if pattern[current_position] == pattern[matched_prefix_length]:
            matched_prefix_length += 1
            lps[current_position] = matched_prefix_length
            current_position += 1

        else:

            if matched_prefix_length != 0:
                matched_prefix_length = lps[matched_prefix_length - 1]

            else:
                lps[current_position] = 0
                current_position += 1

    return lps


def kmp_search(text, pattern):
    lps = compute_lps(pattern)

    text_position = 0
    pattern_position = 0

    positions = []

    while text_position < len(text):
        if pattern[pattern_position] == text[text_position]:
            text_position += 1
            pattern_position += 1

            if pattern_position == len(pattern):
                positions.append(text_position - pattern_position)
                pattern_position = lps[pattern_position - 1]

        else:
            if pattern_position != 0:
                pattern_position = lps[pattern_position - 1]
            else:
                text_position += 1

    return positions

if __name__ == "__main__":

    text = "ABABDABACDABABCABAB"
    pattern = "ABABC"

    print(kmp_search(text, pattern))