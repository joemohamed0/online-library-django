// admin-books.js - opens the delete confirmation dialog.
// JavaScript only shows the dialog; the delete itself is the POST form inside it.
(function () {
  var dialog = document.getElementById("delete-dialog");
  var dialogTitle = document.getElementById("dialog-title");
  var deleteForm = document.getElementById("delete-form");

  document.querySelectorAll(".delete-btn").forEach(function (button) {
    button.addEventListener("click", function () {
      dialogTitle.textContent = "Delete the book \"" + button.dataset.title + "\"?";
      deleteForm.action = button.dataset.url;   // which book to delete
      dialog.showModal();
    });
  });

  document.getElementById("dialog-cancel").addEventListener("click", function () {
    dialog.close();            // nothing is sent, the data stays untouched
  });
})();
