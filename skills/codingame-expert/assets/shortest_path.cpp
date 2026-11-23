// Directed nonnegative graph; demo bound: n<=100000, w<=10^12.
#include <iostream>
#include <vector>
#include <queue>
#include <utility>
#include <functional>
#include <limits>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, s, t;
    if (!(cin >> n >> m >> s >> t)) return 0;
    vector<vector<pair<int, long long>>> adj(n);
    for (int i = 0; i < m; ++i) {
        int u, v; long long w;
        cin >> u >> v >> w;
        if (w < 0) return 2;
        adj[u].push_back({v, w});
    }
    const long long INF = numeric_limits<long long>::max();
    vector<long long> dist(n, INF);
    using State = pair<long long, int>;
    priority_queue<State, vector<State>, greater<State>> queue;
    dist[s] = 0;
    queue.push({0, s});
    while (!queue.empty()) {
        const auto state = queue.top(); queue.pop();
        long long cost = state.first;
        int u = state.second;
        if (cost != dist[u]) continue;
        if (u == t) { cout << cost << '\n'; return 0; }
        for (const auto& edge : adj[u]) {
            int v = edge.first; long long w = edge.second;
            if (w > INF - cost) continue;
            long long candidate = cost + w;
            if (candidate < dist[v]) {
                dist[v] = candidate;
                queue.push({candidate, v});
            }
        }
    }
    cout << -1 << '\n';
}
