// A 18. fejezet végállapota: zsetonszámoló

// Az ár nem változik, a darabszám igen
const tokenPrice = 200;
let count = 1;

// A két hely az oldalon, ahova írni fogunk
const countText = document.querySelector("#count");
const priceText = document.querySelector("#price");

// Kiírja a darabszámot és az árat; mindkét gomb ezt hívja
function showCount() {
  countText.textContent = count;
  priceText.textContent = count * tokenPrice;
}

document.querySelector("#plus").addEventListener("click", function () {
  count = count + 1;
  showCount();
});

document.querySelector("#minus").addEventListener("click", function () {
  // Egynél kevesebb zseton nincs
  if (count > 1) {
    count = count - 1;
  }
  showCount();
});

// Egyetlen attribútum, a színeket a Bootstrap cseréli le
document.querySelector("#theme").addEventListener("click", function () {
  document.documentElement.setAttribute("data-bs-theme", "dark");
});

console.log("A zsetonszámoló elindult.");
