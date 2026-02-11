(function () {
  const searchInput = document.getElementById("task-search");
  const tableBody = document.getElementById("task-table-body");
  if (!searchInput || !tableBody) return;

  const priorityLabels = {
    low: "Low",
    medium: "Medium",
    high: "High",
    urgent: "Urgent",
  };
  const statusLabels = {
    todo: "To Do",
    in_progress: "In Progress",
    completed: "Completed",
    blocked: "Blocked",
  };

  function renderRow(task) {
    const tr = document.createElement("tr");
    tr.innerHTML =
      '<td><a href="/tasks/' +
      task.id +
      '/">' +
      escapeHtml(task.title) +
      "</a></td>" +
      '<td><a href="/projects/' +
      task.project +
      '/">' +
      escapeHtml(task.project_name) +
      "</a></td>" +
      "<td>" +
      escapeHtml(task.assigned_to) +
      "</td>" +
      "<td>" +
      (priorityLabels[task.priority] || task.priority) +
      "</td>" +
      "<td>" +
      (statusLabels[task.status] || task.status) +
      "</td>" +
      "<td>" +
      escapeHtml(task.due_date) +
      "</td>" +
      "<td>" +
      '<a href="/tasks/' +
      task.id +
      '/" class="btn btn-sm btn-outline-primary">View</a> ' +
      '<a href="/tasks/' +
      task.id +
      '/edit/" class="btn btn-sm btn-outline-secondary">Edit</a> ' +
      '<a href="/tasks/' +
      task.id +
      '/delete/" class="btn btn-sm btn-outline-danger">Delete</a>' +
      "</td>";
    return tr;
  }

  function escapeHtml(text) {
    if (text == null) return "";
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
  }

  function renderEmpty() {
    const tr = document.createElement("tr");
    tr.innerHTML = '<td colspan="7" class="text-center">No tasks found.</td>';
    return tr;
  }

  let timeoutId;
  function doSearch() {
    const query = searchInput.value.trim();
    const url =
      "/api/tasks/" + (query ? "?search=" + encodeURIComponent(query) : "");
    fetch(url, { credentials: "same-origin" })
      .then(function (r) {
        return r.json();
      })
      .then(function (tasks) {
        tableBody.innerHTML = "";
        if (tasks.length === 0) {
          tableBody.appendChild(renderEmpty());
        } else {
          tasks.forEach(function (task) {
            tableBody.appendChild(renderRow(task));
          });
        }
      })
      .catch(function () {
        tableBody.innerHTML = "";
        tableBody.appendChild(renderEmpty());
      });
  }

  searchInput.addEventListener("input", function () {
    clearTimeout(timeoutId);
    timeoutId = setTimeout(doSearch, 250);
  });

  const searchBtn = document.getElementById("task-search-btn");
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
})();
