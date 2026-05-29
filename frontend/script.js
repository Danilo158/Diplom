const API = "http://127.0.0.1:8000";

async function createTask() {
    const data = {
        title: document.getElementById("title").value,
        description: document.getElementById("description").value,
        deadline: document.getElementById("deadline").value,
        priority: document.getElementById("priority").value
    };

    await fetch(API + "/tasks", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    loadTasks();
}

async function loadTasks() {
    const res = await fetch(API + "/tasks");
    const tasks = await res.json();

    const list = document.getElementById("tasks");
    list.innerHTML = "";

    tasks
        .filter(t => t.parent_id === null)
        .forEach(task => renderTask(task, tasks, list));
}

function renderTask(task, allTasks, container) {
    const li = document.createElement("li");
    li.innerHTML = `
        <b>${task.title}</b> (${task.status})
        <button onclick="completeTask(${task.id})">✔</button>
    `;
    container.appendChild(li);

    allTasks
        .filter(t => t.parent_id === task.id)
        .forEach(sub => {
            const subLi = document.createElement("li");
            subLi.className = "subtask";
            subLi.innerHTML = `
                ${sub.title} (${sub.status})
                <button onclick="completeTask(${sub.id})">✔</button>
            `;
            container.appendChild(subLi);
        });
}

async function completeTask(id) {
    await fetch(`${API}/tasks/${id}/complete`, {method: "POST"});
    loadTasks();
}

async function loadStats() {
    const res = await fetch(API + "/stats");
    const data = await res.json();

    document.getElementById("stats").innerHTML = `
        <p>Середній час виконання: ${data.avg_hours?.toFixed(2) || "—"} год</p>
        <p>Найпродуктивніший день: ${data.best_day || "—"}</p>
    `;
}

loadTasks();
