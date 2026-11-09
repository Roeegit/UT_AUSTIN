#include <bits/stdc++.h>
using namespace std;

int main () {
    int d, n;
    cin >> d >> n;
    vector<vector<pair<int,double>>> adj(n+1);
    for(int i = 0;  i < n ; i ++) {
        int a, b;
        double c;
        cin >> a >> b >> c;
        adj[a].push_back({b,c});
    }
    vector<double> p(n+1, 0.0);
    vector<int> visited(n + 1, 0);
    p[1] = 1.0;
    priority_queue<pair<double,int>> pq;
    pq.push({1.0, 1});
    while(!pq.empty()) {
        auto [curr_prob, dest] = pq.top();
        pq.pop();
        if(visited[dest]) {
            continue;
        }
        visited[dest] = 1;
        for(auto [b,c] : adj[dest]) {
            double new_prob = curr_prob * c;
            if(new_prob > p[b]) {
                pq.push({new_prob,b});
                p[b] = new_prob;

            }
        }

    }
    cout  << fixed << setprecision(5) << p[n] << endl;
    return 0;

}