import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if len(seqs) == 0:
        return np.zeros((0,0), dtype=np.int32)
    max_len = max_len or max([len(seq) for seq in seqs])
    rval = np.zeros((len(seqs), max_len), dtype=np.int32) + pad_value
    # Your code here
    for i, seq in enumerate(seqs):
        rval[i, :len(seq)] = seq[:max_len]
    return rval
        