function animatePath(path) {
    let i = 0;
    const delay = path.length > 200 ? 20 : 50; 

    const interval = setInterval(() => {
        if (i >= path.length) {
            clearInterval(interval);
            highlight(0, 0, '#00ff00');
            const last = path[path.length-1];
            highlight(last[0], last[1], '#00ff00');
            return;
        }
        const [x, y] = path[i];
        highlight(x, y, '#90ee90');
        i++;
    }, delay);
}

function highlight(x, y, color) {
    const row = document.querySelector(`#maze-table tr:nth-child(${x + 1})`);
    if (row) {
        const cell = row.querySelector(`td:nth-child(${y + 1})`);
        if (cell) {
            cell.style.backgroundColor = color;
            cell.style.transition = 'background-color 0.3s';
        }
    }
}

function exportToJson(mazeJson) {
    const blob = new Blob([mazeJson], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'maze.json';
    a.click();
    URL.revokeObjectURL(url);
}