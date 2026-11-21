// 1




// 2

// Function Expression-ში და Function Declaration-ში განსხვავებებია მათ სინტაქსში. Function Declaration-ში ფუნქციის შესაქმნელად გამოგვყვავს function,
//  შემდეგ ფუნქციის სახელი, ()-ბი, პარამეტრები და {} კოდის ბლოკი, ხოლო Function Expression-ში ვქმნით const ცვლადს, ვუტოლებთ function-ს, შემდეგ (), პარამეტრები და 
// {} კოდის ბლოკი.


// 3

// main

const plusFive = function(age){
    age = prompt("Enter your age:")
    console.log(`Your age: ${age} / After five years: ${five(age)}`)
}

// helper

const five = function(age){
    return age + 5
}

plusFive()


// 4

// main

const smth = (number) => {

}

// helper

const smth2 = (number) => {
    console.log(Math.random(1) * number)
}

const smth3 = (number) => {
    console.log(Math.)
}