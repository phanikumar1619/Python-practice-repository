function reverseString(text) {
    let reversed = "";

    for (let i = text.length - 1; i >= 0; i--) {
        reversed = reversed + text[i];
    }

    return reversed;
}

let word = "JavaScript";

console.log("Original String:", word);
console.log("Reversed String:", reverseString(word));

if (reverseString("madam") === "madam") {
    console.log("madam is a Palindrome");
}
