// signup.js - sign-up form (client side only, the server checks everything again).
// JavaScript checks the password match and asks the server if the username / email is taken.
(function () {
  var form = document.getElementById("signup-form");
  var usernameInput = document.getElementById("id_username");
  var emailInput = document.getElementById("id_email");
  var passwordInput = document.getElementById("id_password1");
  var confirmInput = document.getElementById("id_password2");

  // Asks the server (check_username / check_email views). The answer is {"taken": true/false}.
  function checkTaken(input, url, paramName, message) {
    var value = input.value.trim();
    if (value === "") {
      input.setCustomValidity("");
      return;
    }
    fetch(url + "?" + paramName + "=" + encodeURIComponent(value))
      .then(function (response) {
        return response.json();
      })
      .then(function (data) {
        // Ignore old answers if the user kept typing
        if (input.value.trim() === value) {
          input.setCustomValidity(data.taken ? message : "");
        }
      })
      .catch(function () {
        input.setCustomValidity(""); // if the check fails the server still decides on submit
      });
  }

  function checkUsername() {
    checkTaken(usernameInput, form.dataset.checkUsername, "username", "This username is already taken.");
  }

  function checkEmail() {
    checkTaken(emailInput, form.dataset.checkEmail, "email", "This email is already registered.");
  }

  // Confirm password must equal password (re-run when either field changes)
  function checkConfirm() {
    var mismatch = confirmInput.value !== passwordInput.value;
    confirmInput.setCustomValidity(mismatch ? "Passwords do not match." : "");
  }

  watchChecks(form, [usernameInput], checkUsername);
  watchChecks(form, [emailInput], checkEmail);
  watchChecks(form, [passwordInput, confirmInput], checkConfirm);
})();
