def max_crossing_profit(changes, low, mid, high):
    left_sum = float('-inf')
    total = 0
    max_left = mid
    for i in range(mid, low - 1, -1):
        total += changes[i]
        if total > left_sum:
            left_sum = total
            max_left = i

    right_sum = float('-inf')
    total = 0
    max_right = mid + 1
    for j in range(mid + 1, high + 1):
        total += changes[j]
        if total > right_sum:
            right_sum = total
            max_right = j

    return max_left, max_right, left_sum + right_sum

def find_max_profit(changes, low, high):
    if low == high:
        return low, high, changes[low]
    mid = (low + high) // 2
    left_low, left_high, left_sum = find_max_profit(changes, low, mid)
    right_low, right_high, right_sum = find_max_profit(changes, mid + 1, high)
    cross_low, cross_high, cross_sum = max_crossing_profit(changes, low, mid, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum

prices = [100, 113, 110, 85, 105, 102, 86, 63, 81, 101, 94, 106, 101, 79, 94, 90, 97]
daily_changes = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
buy_day, sell_day, profit = find_max_profit(daily_changes, 0, len(daily_changes) - 1)
print(f"Buy after day {buy_day}, Sell after day {sell_day + 1}, Max Profit: {profit}")
