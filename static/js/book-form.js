// book-form.js - Add / Edit book form (client side).
// HTML5 attributes do most of the work; JavaScript only rejects text made of spaces.
(function () {
  var form = document.getElementById("book-form");
  watchNotBlank(form, [
    document.getElementById("id_title"),
    document.getElementById("id_author"),
    document.getElementById("id_description")
  ]);
})();
