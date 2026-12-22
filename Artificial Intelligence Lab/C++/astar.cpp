#include <bits/stdc++.h>
using namespace std;

map<char, vector<pair<char, int>>> graph;
map<char, int> heuristic;

void AStar(char source, char goal)
{
    map<char, int> gCost;
    map<char, char> parent;

    // Initialize all gCost as infinity
    for (auto node : graph)
        gCost[node.first] = INT_MAX;

    priority_queue<
        pair<int, char>,
        vector<pair<int, char>>,
        greater<pair<int, char>>
    > pq;

    gCost[source] = 0;
    pq.push({heuristic[source], source});

    while (!pq.empty())
    {
        char current = pq.top().second;
        pq.pop();

        if (current == goal)
            break;

        for (auto neighbor : graph[current])
        {
            char next = neighbor.first;
            int cost = neighbor.second;

            if (gCost[current] + cost < gCost[next])
            {
                gCost[next] = gCost[current] + cost;
                parent[next] = current;

                int f = gCost[next] + heuristic[next];
                pq.push({f, next});
            }
        }
    }

    cout << "Shortest Cost = " << gCost[goal] << endl;

    vector<char> path;

    char node = goal;

    while (node != source)
    {
        path.push_back(node);
        node = parent[node];
    }

    path.push_back(source);

    reverse(path.begin(), path.end());

    cout << "Path : ";

    for (char x : path)
        cout << x << " ";

    cout << endl;
}

int main()
{
    int node,edge;

    cout << "Enter number of node and edges: ";
    cin >>node>> edge;

    cout << "Enter edges (u v cost):\n";

    while (edge--)
    {
        char u, v;
        int cost;

        cin >> u >> v >> cost;

        graph[u].push_back({v, cost});
        graph[v].push_back({u, cost});   
    }

    cout << "Enter node and heuristic:\n";

    while (node--)
    {
        char x;
        int y;

        cin >> x>>y;

        heuristic[x] = y;
    }

    char source, goal;

    cout << "Enter source and goal: ";
    cin >> source >> goal;

    AStar(source, goal);

    return 0;
}


/*
7 9


a b 4
a c 3
b e 12
b f 5
c d 7
c e 10
d e 2
e z 5
f z 16


a 14
b 12
c 11
d 6
e 4
f 11
z 0



a z

*/