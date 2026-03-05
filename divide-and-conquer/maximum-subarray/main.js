function maxCrossingSubarray(arr, left, mid, right) {
    let leftSum = -Infinity;
    let sum = 0;
    for (let i = mid; i >= left; i--) {
        sum += arr[i];
        if (sum > leftSum) {
            leftSum = sum;
        }
    }

    let rightSum = -Infinity;
    sum = 0;
    for (let j = mid + 1; j <= right; j++) {
        sum += arr[j];
        if (sum > rightSum) {
            rightSum = sum;
        }
    }

    return leftSum + rightSum;
}

function maxSubarray(arr, left, right) {
    if (left === right) {
        return arr[left];
    }

    const mid = Math.floor((left + right) / 2);

    const leftMax = maxSubarray(arr, left, mid);
    const rightMax = maxSubarray(arr, mid + 1, right);
    const crossMax = maxCrossingSubarray(arr, left, mid, right);

    return Math.max(leftMax, rightMax, crossMax);
}

const arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4];

const result = maxSubarray(arr, 0, arr.length - 1);

console.log("Nama    : Zheka Baila")
console.log("NIM     : 247006111152")

console.log("Algoritma : Maximum Subarray (Divide and Conquer)")

console.log("Array             :", arr.join(", "));
console.log("n                 :", arr.length);
console.log("Nilai subarray max:", result);