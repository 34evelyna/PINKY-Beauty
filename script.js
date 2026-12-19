let cart = [];
let chosenCategory = "All";

const formatMoney = value => Number(value).toLocaleString() + " FCFA";

function updateCart() {
  const count = cart.reduce((sum, item) => sum + item.qty, 0);
  const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
  document.getElementById("cart-count").textContent = count;
  document.getElementById("cart-total").textContent = total.toLocaleString();

  document.getElementById("cart-items").innerHTML = cart.length
    ? cart.map((item, index) => `
      <p>${item.name} × ${item.qty} — ${formatMoney(item.price * item.qty)}
      <button type="button" onclick="removeItem(${index})">Remove</button>
      <button type="button" onclick="changeQuantity(${index}, -1)">−</button>
      <button type="button" onclick="changeQuantity(${index}, 1)">+</button></p>
    `).join("")
    : "Your cart is empty.";
}

function removeItem(index) {
  cart.splice(index, 1);
  updateCart();
}

function changeQuantity(index, change) {
  cart[index].qty += change;
  if (cart[index].qty <= 0) cart.splice(index, 1);
  updateCart();
}

document.querySelectorAll(".add-to-cart").forEach(button => {
  button.addEventListener("click", () => {
    const card = button.closest(".product");
    const qty = Math.max(1, Math.min(20, Number(card.querySelector(".quantity").value) || 1));
    const productId = Number(button.dataset.id);
    const existing = cart.find(item => item.id === productId);

    if (existing) existing.qty += qty;
    else cart.push({id: productId, name: button.dataset.name, price: Number(button.dataset.price), qty});

    updateCart();
  });
});

document.getElementById("clear-cart").addEventListener("click", () => {
  cart = [];
  updateCart();
});

document.getElementById("checkout-button").addEventListener("click", () => {
  if (cart.length === 0) {
    alert("Your cart is empty!");
    return;
  }

  const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
  document.getElementById("order-details").innerHTML = cart.map(item =>
    `<p>${item.name} × ${item.qty} — ${formatMoney(item.price * item.qty)}</p>`
  ).join("");
  document.getElementById("checkout-total").textContent = total.toLocaleString();
  document.getElementById("order-items").value = cart.map(item => `${item.name} x${item.qty}`).join(", ");
  document.getElementById("order-total").value = total;

  const checkoutArea = document.getElementById("checkout-area");
  checkoutArea.hidden = false;
  checkoutArea.scrollIntoView({behavior: "smooth"});
});

document.getElementById("search").addEventListener("input", filterProducts);

document.querySelectorAll(".filter").forEach(button => {
  button.addEventListener("click", () => {
    chosenCategory = button.dataset.category;
    document.querySelectorAll(".filter").forEach(item =>
      item.classList.toggle("active", item === button)
    );
    filterProducts();
  });
});

function filterProducts() {
  const query = document.getElementById("search").value.toLowerCase();
  document.querySelectorAll(".product").forEach(card => {
    const matchesText = card.textContent.toLowerCase().includes(query);
    const matchesCategory = chosenCategory === "All" || card.dataset.category === chosenCategory;
    card.style.display = matchesText && matchesCategory ? "" : "none";
  });
}

updateCart();
