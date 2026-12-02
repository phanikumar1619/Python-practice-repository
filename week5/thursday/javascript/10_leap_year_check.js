function isLeapYear(year) {
    if ((year % 4 === 0 && year % 100 !== 0) || year % 400 === 0) {
        return true;
    }
    return false;
}

let years = [2000, 1900, 2024, 2026, 2028];

for (let year of years) {
    if (isLeapYear(year)) {
        console.log(year + " is a Leap year");
    } else {
        console.log(year + " is not a Leap year");
    }
}
