function merge(arr, left, mid, right) {
    const leftArr = arr.slice(left, mid + 1);
    const rightArr = arr.slice(mid + 1, right + 1);

    let i = 0;
    let j = 0;
    let k = left;

    while (i < leftArr.length && j < rightArr.length) {
        if (leftArr[i] <= rightArr[j]) {
            arr[k] = leftArr[i];
            i++;
        } else {
            arr[k] = rightArr[j];
            j++;
        }
        k++;
    }

    while (i < leftArr.length) {
        arr[k] = leftArr[i];
        i++;
        k++;
    }

    while (j < rightArr.length) {
        arr[k] = rightArr[j];
        j++;
        k++;
    }
}

function mergeSort(arr, left, right) {
    if (left >= right) {
        return;
    }

    const mid = Math.floor((left + right) / 2);

    mergeSort(arr, left, mid);
    mergeSort(arr, mid + 1, right);
    merge(arr, left, mid, right);
}

const arr = [38, 27, 43, 3, 9, 82, 10];

const arrBefore = [...arr];
mergeSort(arr, 0, arr.length - 1);

console.log("Nama    : Zheka Baila")
console.log("NIM     : 247006111152")

console.log("Algoritma : Merge Sort (Divide and Conquer)")

console.log("Array awal   :", arrBefore.join(", "));
console.log("Array terurut:", arr.join(", "));
console.log("n            :", arr.length);