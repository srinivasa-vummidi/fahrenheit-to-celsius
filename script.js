const form = document.querySelector("#converter-form");
const fahrenheitInput = document.querySelector("#fahrenheit");
const resultValue = document.querySelector("#result-value");
const resultMessage = document.querySelector("#result-message");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const fahrenheit = Number(fahrenheitInput.value);
  if (!Number.isFinite(fahrenheit)) {
    fahrenheitInput.reportValidity();
    return;
  }

  const celsius = ((fahrenheit - 32) * 5) / 9;
  const formattedCelsius = new Intl.NumberFormat(undefined, {
    maximumFractionDigits: 2,
  }).format(celsius);

  resultValue.innerHTML = `${formattedCelsius} <span>°C</span>`;
  resultMessage.textContent = `${fahrenheit} °F converted to Celsius`;
});
