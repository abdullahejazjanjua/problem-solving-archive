#include <iostream>
#include <string>
#include <vector>
#include <utility>
#include <cmath>

int main() {
    std::string input;
    std::vector<std::pair<char, std::pair<int, int>>> trees;
    std::vector<std::vector<char>> grid;
    int i = 0;
    while(std::cin >> input) {
        grid.emplace_back(input.begin(), input.end());
        for (int j = 0; j < input.size(); j++) {
            if (input[j] == '#') {
                trees.push_back({input[j], {i, j}});
                // std::cout << "(" << i << ", " << j << ")" << std::endl;
            }
        }
        i++;
    }

    int num_sq = 0;
    for (int i = 0; i < trees.size(); i++) {
        auto [_, coords] = trees[i];
        auto [idx_0, jdx_0] = coords;

        for (int j = i + 1; j < trees.size(); j++) {
            auto [_, coords] = trees[j];
            auto [idx_1, jdx_1] = coords;

            auto row_dist = idx_1 - idx_0;
            auto col_dist = jdx_1 - jdx_0;

            int idx_0_prime = idx_0 + col_dist;
            int jdx_0_prime = jdx_0 - row_dist;
            int idx_1_prime = idx_1 + col_dist;
            int jdx_1_prime = jdx_1 - row_dist;

            // check for squares
            if (
                // bounds checking
                idx_0_prime >= 0 && idx_1_prime >= 0 &&
                jdx_0_prime >= 0 && jdx_1_prime >= 0 &&
                idx_0_prime < grid.size() && idx_1_prime < grid.size() &&
                jdx_0_prime < grid[idx_0].size() && jdx_1_prime < grid[idx_1].size() &&

                // ensure (idx_0, jdx_0) is left-most corner
                (idx_0 < idx_1 || (idx_0 == idx_1 && jdx_0 < jdx_1)) &&
                (idx_0 < idx_0_prime || (idx_0 == idx_0_prime && jdx_0 < jdx_0_prime)) &&
                (idx_0 < idx_1_prime || (idx_0 == idx_1_prime && jdx_0 < jdx_1_prime)) &&

                // Does this form a square?
                grid[idx_0_prime][jdx_0_prime] == '#' && grid[idx_1_prime][jdx_1_prime] == '#'
            )
            {
                    num_sq++;
            }
        }
    }
    std::cout << "Total squares: " << num_sq << std::endl;
}
