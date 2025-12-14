import json
from django.shortcuts import render
from .services.maze_generation import generate_maze
from .services.dfs import dfs_iterative as dfs


def maze_view(request):
    if request.method == 'POST':
        n = int(request.POST.get('n', 15))
        density = float(request.POST.get('density', 0.4))
        
        maze = generate_maze(n, density)
        maze_json = json.dumps(maze)

        return render(request, 'maze_result.html', {
            'maze': maze,
            'maze_json': maze_json
        })
    
    return render(request, 'maze_form.html')


def solve_view(request):
    if request.method == 'POST':
        maze_json = request.POST['maze_json']
        maze = json.loads(maze_json)

        found, path_tuples = dfs(maze)
        path_js = [list(cell) for cell in path_tuples] 

        return render(request, 'maze_result.html', {
            'maze': maze,
            'maze_json': maze_json,
            'path_json': json.dumps(path_js),
            'found': found
        })

    return render(request, 'maze_form.html')