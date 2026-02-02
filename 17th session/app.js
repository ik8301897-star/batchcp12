// Select container
let container = document.getElementById("container");

async function getData() {
    try {
        let res = await fetch("https://dummyjson.com/products");
        let data = await res.json(); // await use kiya
        let products = data.products;

        console.log(products); // array check

        products.forEach(product => { // variable name clear
            let newDiv = document.createElement("div");

            newDiv.innerHTML = `
                <h2>${product.title}</h2>
                <img src="${product.images[0]}" alt="${product.title}" style="height:200px;">
            `;

            container.appendChild(newDiv);
        });

    } catch (err) {
        console.error("Error fetching data:", err);
    }
}

getData();
