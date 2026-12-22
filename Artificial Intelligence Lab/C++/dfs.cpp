#include<bits/stdc++.h>
using namespace std;

map<char,vector<char>>graph;
map<char,bool>visited;

bool dfs(char s,char g)
{
    visited[s] = true;
    cout<<s<<" ";

    if(s == g)
        return true;
    
    for(auto child: graph[s])
    {
        if(!visited[child])
        {
            if(dfs(child,g))
                return true;
        }
    }
    return false;
}

int main()
{
    int node,edge;
    cout<<"Enter the node and edge number: ";
    cin>>node>>edge;

    cout<<"Enter the directed edges:\n";
    while (edge--)
    {
        char u,v;
        cin>>u>>v;
        graph[u].push_back(v);
    }

    char source,goal;
    cout<<"Enter the source and goal: ";
    cin>>source>>goal;

    if(!dfs(source,goal)) cout<<"\nGoal is not found!";
    return 0;
    
}


/**

8 7

A B
A C
A D
B E
B F
D G
E H

A F
 */