#include <vector>
#include <unordered_map>
#include <iostream>
#include <algorithm>
using namespace std;
long long check(long long half) {
    return (((half + 1) * half)* (2 * half + 1))/6;
}

 
int main() {
    int n;
    cin >> n;
    for(int i = 0; i < n; i++) {
        long long in;
        cin >> in;
        int l = 1;
        int r = 1512307;
        long long answer = 0;
        while(l <= r) {
            long long half =  (l+r)/2;
            long long result = check(half);
            if(result == in) {
                answer = half;
                l = r;
                break;
            } else if (result < in) {
                l = half + 1;
            } else {
                r = half - 1;
            }
        }
        cout << answer << "\n";
    }
    return 0;
}

