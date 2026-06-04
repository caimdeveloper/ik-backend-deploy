(function () {
  "use strict";

  // Сворачиваемые секции в форме редактирования (например, переводы EN/KG).
  // Логика: при загрузке секции с классом "ik-collapsible" сворачиваются.
  // Заголовок секции переключает состояние по клику. Безопасно: если скрипт
  // не выполнится, секции просто останутся развёрнутыми и все поля доступны.
  document.addEventListener("DOMContentLoaded", function () {
    var sections = document.querySelectorAll("fieldset.ik-collapsible");

    sections.forEach(function (section) {
      var title = section.querySelector("h5.title, .title");
      if (!title) return;

      // Стартуем в свёрнутом виде, но НЕ если внутри есть поле с ошибкой —
      // тогда секцию надо показать пользователю.
      if (!section.querySelector(".errors, .errorlist")) {
        section.classList.add("ik-collapsed");
      }

      title.addEventListener("click", function () {
        section.classList.toggle("ik-collapsed");
      });
    });
  });
})();
