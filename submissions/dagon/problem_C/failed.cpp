#include <vector>
#include <unordered_map>
#include <iostream>
#include <algorithm>
using namespace std;

int main (){
    int p, n;
    cin >> p >> n;
    vector<pair<double, int>> val;
    for(int i = 0; i < n; i++) {
        double price; int pounds;
        cin >> price >> pounds;
        double value = price/pounds;
        val.push_back({value, pounds});
    }
    sort(val.begin(), val.end());
    double totalPrice = 0;
    int currentPounds = 0;
    int index = 0;
    while(index < n && currentPounds < p) {
        double ratio  = val[index].first;
        int number = val[index].second;
        totalPrice += ratio * number;
        currentPounds += number;
        index++;
    }
    if(currentPounds < p) {
        cout << 2;
    } else {
        cout << totalPrice;
    }

     return 0;

}