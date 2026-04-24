# utils.py
def check_length_consistency(data):
    lengths = [len(v) for v in data.values()]
    return len(set(lengths)) == 1