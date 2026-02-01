const API_URL = "/students";

let currentPage = 1;
let totalPages = 1;
const perPage = 5;

document.addEventListener("DOMContentLoaded", () => {
    loadStudents();
    document.getElementById("studentForm").addEventListener("submit", saveStudent);
});

async function loadStudents() {
    const search = document.getElementById("search").value;
    const sortBy = document.getElementById("sortBy").value;
    const order = document.getElementById("order").value;

    const res = await fetch(`${API_URL}?search=${search}&sort_by=${sortBy}&order=${order}&page=${currentPage}&per_page=${perPage}`);
    const data = await res.json();

    const table = document.getElementById("studentTable");
    table.innerHTML = "";

    data.students.forEach(s => {
        table.innerHTML += `
            <tr border="1">
                <td>${s.id}</td>
                <td>${s.name}</td>
                <td>${s.email}</td>
                <td>
                    <button onclick="editStudent(${s.id}, '${s.name}', '${s.email}')">Edit</button>
                    <button onclick="deleteStudent(${s.id})">Delete</button>
                </td>
            </tr>
        `;
    });

    
    totalPages = data.pages;
    currentPage = data.current_page;

    document.getElementById("pageInfo").innerText =
        `Page ${currentPage} of ${totalPages}`;

    
}

function changePage(direction) {
    const newPage = currentPage + direction;

    if (newPage < 1 || newPage > totalPages) return;

    currentPage = newPage;
    loadStudents();
}

async function saveStudent(e) {
    e.preventDefault();

    const id = document.getElementById("studentId").value;
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;

    const method = id ? "PUT" : "POST";
    const url = id ? `${API_URL}/${id}` : API_URL;

    await fetch(url, {
        method: method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email })
    });

    document.getElementById("studentForm").reset();
    document.getElementById("studentId").value = "";

    currentPage = 1; 
    loadStudents();
}

function editStudent(id, name, email) {
    document.getElementById("studentId").value = id;
    document.getElementById("name").value = name;
    document.getElementById("email").value = email;
}

async function deleteStudent(id) {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });

    if (currentPage > 1 && document.querySelectorAll("#studentTable tr").length === 1) {
        currentPage--;
    }

    loadStudents();
}
