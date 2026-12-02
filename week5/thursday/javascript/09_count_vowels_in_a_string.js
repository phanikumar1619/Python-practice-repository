function countVowels(text) {
    let vowels = "aeiou";
    let count = 0;

    for (let ch of text.toLowerCase()) {
        if (vowels.includes(ch)) {
            count++;
        }
    }

    return count;
}

let sentence = "Learning JavaScript is Fun";

console.log("String:", sentence);
console.log("Number of vowels:", countVowels(sentence));
