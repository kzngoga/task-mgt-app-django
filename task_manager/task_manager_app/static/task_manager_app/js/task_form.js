(function () {
  const form = document.getElementById("task-form");
  if (!form) return;

  const taskId = form.dataset.taskId;
  const url = taskId ? "/api/tasks/" + taskId + "/" : "/api/tasks/";
  const method = taskId ? "PATCH" : "POST";
  const msgEl = document.getElementById("form-message");
  const submitBtn = form.querySelector('button[type="submit"]');

  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const data = Object.fromEntries(new FormData(form));
    if (!data.completed_date) data.completed_date = null;

    submitBtn.disabled = true;
    msgEl.style.display = "none";

    try {
      const res = await fetch(url, {
        method: method,
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": form.querySelector("[name=csrfmiddlewaretoken]").value,
        },
        body: JSON.stringify(data),
      });

      const json = await res.json();

      if (res.ok) {
        msgEl.textContent = "Task saved successfully.";
        msgEl.className = "alert alert-success mt-2";
        msgEl.style.display = "block";
        if (!taskId) setTimeout(() => (window.location.href = "/tasks/"), 1000);
      } else {
        msgEl.textContent =
          "Error: " +
          (json.detail || Object.values(json)[0]?.[0] || "Save failed.");
        msgEl.className = "alert alert-danger mt-2";
        msgEl.style.display = "block";
      }
    } catch (err) {
      msgEl.textContent = "Error: " + err.message;
      msgEl.className = "alert alert-danger mt-2";
      msgEl.style.display = "block";
    } finally {
      submitBtn.disabled = false;
    }
  });
})();
