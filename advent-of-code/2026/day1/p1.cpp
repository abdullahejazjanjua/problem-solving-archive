#include <algorithm>
#include <iostream>
#include <iterator>
#include <string>
#include <unordered_map>
#include <set>
#include <cstdlib>
#include <utility>

int main() {
    std::string waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";
    std::string program;
    std::unordered_map<char, std::set<int>> positions;
    std::unordered_map<char, int> freq;
    std::cin >> program;

    auto wit = waypoints.begin();
    auto pit = program.begin();
    std::unordered_map<char, std::set<int>::iterator> iters;
    for (auto pit = program.begin(); pit != program.end(); pit++) { // for each char in program
        freq[*pit]++;
        for (auto wit = waypoints.begin(); wit != waypoints.end(); wit++) {
            auto dist = std::distance(waypoints.begin(), wit);
            if (dist == 0) continue;
            if (*pit == *wit) {
                positions[*pit].insert(dist);
            }
        }
        iters[*pit] = positions[*pit].begin();
    }

    int last_idx = 0;
    int total_dist = 0;
    bool should_run;

    while (true) {
        do {
            char max_char = '\0';
            int max_cur_dist = INT_MIN;
            int chosen_idx = -1;

            for (auto &[key, value] : positions) {
                if (freq[key] <= 0) continue;

                while (iters[key] != value.end() && *iters[key] <= last_idx) {
                    iters[key]++;
                }
                if (iters[key] == value.end()) continue;

                int cur_idx = *iters[key];
                if (cur_idx - last_idx > max_cur_dist) {
                    max_cur_dist = cur_idx - last_idx;
                    max_char = key;
                    chosen_idx = cur_idx;
                }
            }

            if (max_char == '\0') break;

            iters[max_char]++;
            last_idx = chosen_idx;
            freq[max_char]--;
            std::cout << max_char << " : " << max_cur_dist << " ";
            total_dist += max_cur_dist;

            should_run = false;
            for (const auto &[key, count] : freq) {
                if (count > 0 && iters[key] != positions[key].end()) {
                    should_run = true;
                    break;
                }
            }
        } while (should_run);

        bool any_non_zero = false;
        for (auto &[key, count] : freq) {
            if (count > 0) {
                any_non_zero = true;
                std::set<int> shifted;
                for (int idx : positions[key]) {
                    shifted.insert(idx + waypoints.size());
                }
                positions[key] = std::move(shifted);
                iters[key] = positions[key].begin();
            }
        }
        if (!any_non_zero) break;
    }
    std::cout << std::endl << "total_dist: " << total_dist << std::endl;
}
