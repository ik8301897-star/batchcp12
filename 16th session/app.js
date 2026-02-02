
let form = document.querySelector("form")
form.addEventListener("submit",function(event){
    event.preventDefault();
    let email = document.querySelector("#email").value

    let password = document.querySelector("#password").value
    console.log(email,":",password);
    alert(`email = ${email}: password = ${password}`)
    
})























// let input = document.querySelector("input")
// input.addEventListener("input",function(event){
//     console.log(event.target.value);
    
// })
















