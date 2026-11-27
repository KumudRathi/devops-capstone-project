
// Task Search Functionality

const searchInput = document.getElementById("taskSearch");

if (searchInput) {

    searchInput.addEventListener("input", function () {

        const searchValue = this.value.toLowerCase().trim();

        const tasks = document.querySelectorAll(".task");

        tasks.forEach(function (task) {

            const taskText = task.querySelector("h3")
                .textContent.toLowerCase();

            if (taskText.includes(searchValue)) {
                task.style.display = "flex";
            } else {
                task.style.display = "none";
            }

        });

    });

}
