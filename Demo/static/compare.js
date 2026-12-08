const form = document.querySelector("#profile");
const fields = [...form.querySelectorAll("input")];
const result = document.querySelector("#results");

function clearError(field) {
  field.removeAttribute("aria-invalid");
  document.getElementById(field.id + "-error").textContent = "";
}

function clearPredictions() {
  result.querySelector(".result-summary").textContent = "Chưa có dự đoán cho hồ sơ này";
  result.querySelectorAll(".model-label").forEach((label) => {
    label.textContent = "Chưa có";
    label.className = "model-label";
  });
}

document.querySelector("#clear").addEventListener("click", () => {
  fields.forEach((field) => {
    field.value = "";
    clearError(field);
  });
  clearPredictions();
  fields[0].focus();
});
form.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && fields.includes(event.target) && !event.isComposing) {
    event.preventDefault();
    form.requestSubmit(form.querySelector(".primary"));
  }
});
form.addEventListener("input", (event) => {
  clearError(event.target);
  clearPredictions();
});

const invalidField = form.querySelector('[aria-invalid="true"]');
if (invalidField) {
  invalidField.focus();
} else if (result.querySelector(".model-label.class-0, .model-label.class-1")) {
  result.focus({ preventScroll: true });
}
