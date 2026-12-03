#include <iostream>
#include <string>
#include <vector>
#include <utility>

int main() {
    std::string input;
    std::vector<std::vector<char>> grid;
    while(std::cin >> input) {
        grid.emplace_back(input.begin(), input.end());
    }

    int num_sq = 0;
    for (auto idx = 0; idx < grid.size(); idx++) { // for each row
        std::vector<std::pair<int, int>> tree_pairs;
        for (auto jdx = 0; jdx < grid[idx].size(); jdx++) { // find all # positions in current row
            if (grid[idx][jdx] == '#') {
                tree_pairs.push_back({idx, jdx});
            }
        }

        // Find all pairs, and check a sq exists
        if (tree_pairs.size() < 2) continue;
        for (int i = 0; i < tree_pairs.size(); i++) {
            for (int j = i + 1; j < tree_pairs.size(); j++) {
                auto [idx_0, jdx_0] = tree_pairs[i];
                auto [idx_1, jdx_1] = tree_pairs[j];
                size_t dist = jdx_1 - jdx_0;

                int idx_0_prime = idx_0 + dist;
                int idx_1_prime = idx_1 + dist;

                if
                (
                    // bounds checking
                    idx_0_prime >= 0 && idx_1_prime >= 0 &&
                    idx_0_prime < grid.size() && idx_1_prime < grid.size() &&

                    // does this form a square?
                    grid[idx_0_prime][jdx_0] == '#' && grid[idx_1_prime][jdx_1] == '#'
                )
                {
                    num_sq++;
                }
            }
        }
        tree_pairs.erase(tree_pairs.begin(), tree_pairs.end());
    }

    std::cout << "Total squares: " << num_sq << std::endl;
}
