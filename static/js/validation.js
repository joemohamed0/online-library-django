// validation.js - shared JavaScript validation helpers.
// A failed check is reported with setCustomValidity, like the browser's own checks.

// HTML5 "required" accepts spaces only, so text made only of spaces is rejected here.
function checkNotBlank(field) {
  var onlySpaces = field.value !== "" && field.value.trim() === "";
  field.setCustomValidity(onlySpaces ? "This field cannot contain only spaces." : "");
}

// Runs checkFn on the input and change events of the given fields, and again on submit.
function watchChecks(form, fields, checkFn) {
  fields.forEach(function (field) {
    field.addEventListener("input", checkFn);
    field.addEventListener("change", checkFn);
  });
  form.addEventListener("submit", function (event) {
    checkFn();
    if (!form.checkValidity()) {
      event.preventDefault();
      form.reportValidity();
    }
  });
  checkFn();
}

// The whitespace-only rule for every text field of a form
function watchNotBlank(form, fields) {
  fields.forEach(function (field) {
    watchChecks(form, [field], function () {
      checkNotBlank(field);
    });
  });
}
