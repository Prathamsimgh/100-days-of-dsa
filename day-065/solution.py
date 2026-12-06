from typing import List


def length_of_lis(nums: List[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Let dp[i] be the length of the longest increasing subsequence that
    ends exactly at index i. For each i, look back at every j < i with
    nums[j] < nums[i] and extend the best of those subsequences by one;
    if no such j exists, the subsequence is just nums[i] itself. The
    answer is the largest dp value over the whole array.
    """
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7, 7, 7, 7]) == 1
    assert length_of_lis([]) == 0
    assert length_of_lis([5]) == 1
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    assert length_of_lis([1, 2, 3, 4, 5]) == 5
    print("all cases passed")
