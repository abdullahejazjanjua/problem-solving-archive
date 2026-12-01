#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
#include <cstdlib>
#include <algorithm>


int main() {
    std::string line;
    std::unordered_map<int, int> count;
    while((std::cin >> line)) {
        int val = atoi(line.c_str());
        count[val]++;
    }

    std::vector<std::pair<int, int>> vec(count.begin(), count.end());

    std::sort(vec.begin(), vec.end(), [](const auto& a, const auto& b) {
        return a.second > b.second;
    });

    int total = 1;
    for (int i = 0; i < 3; i++) {
        auto key = vec[i].first;
        auto val = vec[i].second;
        total *= key;
        std::cout << key << ": " << val << "\n";
    }
    std:: cout << "total: " << total << std::endl;
}
