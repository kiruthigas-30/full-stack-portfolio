async function addProject() {
    const title = document.getElementById("title").value;
    const desc = document.getElementById("desc").value;
    const link = document.getElementById("link").value;

    const response = await fetch("http://127.0.0.1:5000/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        //body: JSON.stringify({ title, desc, link })
    });

    const data = await response.json();
    alert(data.message);
}