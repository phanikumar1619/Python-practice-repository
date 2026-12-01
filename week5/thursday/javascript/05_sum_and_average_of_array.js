let marks = [78, 92, 85, 67, 88];

let sum = 0;

for (let i = 0; i < marks.length; i++) {
    sum = sum + marks[i];
}

let average = sum / marks.length;

console.log("Marks:", marks);
console.log("Sum of marks:", sum);
console.log("Average marks:", average.toFixed(2));
