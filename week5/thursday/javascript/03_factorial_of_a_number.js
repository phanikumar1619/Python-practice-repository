function factorial(n) {
    let result = 1;

    for (let i = 1; i <= n; i++) {
        result = result * i;
    }

    return result;
}

let n = 5;

console.log("Factorial of " + n + " is " + factorial(n));
console.log("Factorial of 0 is " + factorial(0));
console.log("Factorial of 10 is " + factorial(10));
