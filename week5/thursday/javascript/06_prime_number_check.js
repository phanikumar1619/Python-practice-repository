function isPrime(n) {
    if (n <= 1) {
        return false;
    }

    for (let i = 2; i * i <= n; i++) {
        if (n % i === 0) {
            return false;
        }
    }

    return true;
}

let numbers = [1, 2, 7, 10, 13, 25, 29];

for (let number of numbers) {
    if (isPrime(number)) {
        console.log(number + " is a Prime number");
    } else {
        console.log(number + " is not a Prime number");
    }
}
