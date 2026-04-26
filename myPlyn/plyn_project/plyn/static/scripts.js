document.addEventListener("DOMContentLoaded", function () {
    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {
        form.addEventListener("submit", function () {
            alert("작업이 처리되었습니다!");
        });
    });

    const deleteButtons = document.querySelectorAll(".delete-check");

    deleteButtons.forEach(function (button) {
        button.addEventListener("click", function (event) {
            const ok = confirm("정말 삭제하시겠습니까?");
            if (!ok) {
                event.preventDefault();
            }
        });
    });
});
