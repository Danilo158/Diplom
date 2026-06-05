const API = "http://127.0.0.1:8000";

const TOKEN =
localStorage.getItem("token");
let chart = null;
async function loadEmployees() {

    const res = await fetch(
        API + "/employees",
        {
            headers: {
                Authorization:
                    "Bearer " + TOKEN
            }
        }
    );

    const data =
        await res.json();

    document.getElementById(
        "content"
    ).innerHTML = data.map(
        e => `
        <div>
            <b>${e.full_name}</b>
            (${e.department})
        </div>
    `
    ).join("");
}

async function loadStats() {

    const res = await fetch(
        API + "/manager/statistics",
        {
            headers: {
                Authorization:
                "Bearer " + TOKEN
            }
        }
    );

    const data =
        await res.json();

    document.getElementById(
        "content"
    ).innerHTML = data.map(
        s => `
        <div>
            ${s.employee}
            <br>
            Виконано:
            ${s.completed_tasks}
            /
            ${s.total_tasks}
        </div>
        <hr>
    `
    ).join("");
}

async function loadOverdue() {

    const res = await fetch(
        API + "/manager/overdue",
        {
            headers: {
                Authorization:
                "Bearer " + TOKEN
            }
        }
    );

    const data =
        await res.json();

    document.getElementById(
        "content"
    ).innerHTML = data.map(
        t => `
        <div>
            <b>${t.title}</b>
            <br>
            Deadline:
            ${t.deadline}
        </div>
        <hr>
    `
    ).join("");
}

async function loadChart() {

    const res = await fetch(
        API + "/manager/statistics",
        {
            headers: {
                Authorization:
                    "Bearer " + TOKEN
            }
        }
    );

    const data =
        await res.json();

    const names =
        data.map(x => x.employee);

    const efficiency =
        data.map(x => x.efficiency);

    const ctx =
        document.getElementById(
            "chart"
        );

    if (chart) {
        chart.destroy();
    }

    chart = new Chart(ctx, {

        type: "bar",

        data: {

            labels: names,

            datasets: [{

                label:
                    "Ефективність (%)",

                data: efficiency

            }]
        }
    });
}

async function loadWorkload() {

    const res = await fetch(
        API + "/manager/workload",
        {
            headers: {
                Authorization:
                    "Bearer " + TOKEN
            }
        }
    );

    const data =
        await res.json();

    const names =
        data.map(x => x.employee);

    const tasks =
        data.map(x => x.active_tasks);

    if (chart) {
        chart.destroy();
    }

    chart = new Chart(

        document.getElementById(
            "chart"
        ),

        {

            type: "pie",

            data: {

                labels: names,

                datasets: [{

                    data: tasks

                }]
            }
        }
    );
}