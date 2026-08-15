import numpy as np

def DTFT(x, M):
    """
    Parameters:
    ---
    x: a signal which is assumed to start at time n = 0
    M: the number of output points of the DTFT
    
    Returns:
    ---
    X: the samples of the DTFT
    w: corresponding angular frequencies of these samples
    """
    next_power_of_2 = np.ceil(np.log2(max(M, len(x))))
    fftsize = int(np.exp2(next_power_of_2))
    X = np.fft.fftshift(np.fft.fft(x, fftsize))
    w = 2.0 * np.pi * np.fft.fftshift(np.fft.fftfreq(fftsize, 1.0))
    return X, w


def hanning(N):
    """
    Parameters:
    ---
    N: the length of the Hanning window

    Returns:
    ---
    w: the Hanning window of length N
    """
    n = np.arange(N)
    return 0.5 - 0.5 * np.cos(2 * np.pi * n / (N - 1))


def hamming(N):
    """
    Parameters:
    ---
    N: the length of the Hamming window

    Returns:
    ---
    w: the Hamming window of length N
    """
    n = np.arange(N)
    return 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1))


def blackman(N):
    """
    Parameters:
    ---
    N: the length of the Blackman window

    Returns:
    ---
    w: the Blackman window of length N
    """
    n = np.arange(N)
    return 0.42 - 0.5 * np.cos(2 * np.pi * n / (N - 1)) + 0.08 * np.cos(4 * np.pi * n / (N - 1))


def kaiser(N, beta):
    """
    Parameters:
    ---
    N: the length of the Kaiser window
    beta: 

    Returns:
    ---
    w: the Kaiser window of length N and beta
    """
    n = np.arange(N)
    return np.i0(beta * np.sqrt(1 - ((n - (N - 1) / 2)/((N - 1) / 2)) ** 2)) / np.i0(beta)
