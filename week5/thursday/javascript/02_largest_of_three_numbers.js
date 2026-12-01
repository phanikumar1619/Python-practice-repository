function findLargest(a, b, c) {
    if (a >= b && a >= c) {
        return a;
    } else if (b >= a && b >= c) {
        return b;
    } else {
        return c;
    }
}

let a = 25;
let b = 78;
let c = 43;

console.log("Numbers:", a, b, c);
console.log("Largest number is:", findLargest(a, b, c));
