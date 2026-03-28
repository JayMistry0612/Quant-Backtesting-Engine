def generate_signal(prev, prev_prev):
    prev_diff = prev['EMA_20'] - prev['EMA_50']
    prev_prev_diff = prev_prev['EMA_20'] - prev_prev['EMA_50']

    if prev_prev_diff < 0 and prev_diff > 0:      
        return 'buy'
    elif prev_prev_diff > 0 and prev_diff < 0:
        return 'sell'
    return 'hold'