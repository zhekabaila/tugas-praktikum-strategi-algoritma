function binarySearch(arr, left, right, target) {
    if (left > right) {
        return -1;
    }

    const mid = Math.floor((left + right) / 2);

    if (arr[mid] === target) {
        return mid;
    }
    else if (target < arr[mid]) {
        return binarySearch(arr, left, mid - 1, target);
    }
    else {
        return binarySearch(arr, mid + 1, right, target);
    }
}

const arr = [3, 7, 10, 15, 18, 23, 29, 35];
const target = 23;

const index = binarySearch(arr, 0, arr.length - 1, target);

console.log("Nama    : Zheka Baila")
console.log("NIM     : 247006111152")

console.log("Algoritma : Binary Search (Divide and Conquer)")

console.log("Array   :", arr.join(", "));
console.log("Target  :", target);
console.log("n       :", arr.length);
if (index !== -1) {
    console.log("Ditemukan pada indeks :", index);
} else {
    console.log("Target tidak ditemukan");
}