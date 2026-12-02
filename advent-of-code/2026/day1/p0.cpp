#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
#include <cstdlib>
#include <algorithm>


int main() {
    std::string waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";
    std::string program;
    std::cin >> program;

    long total_dist = 0;
    auto wit = waypoints.begin();
    auto pit = program.begin();
    while(pit != program.end()) {
        long cur_dist = 0;

        do {
            cur_dist++;
            wit++;
            if (wit == waypoints.end()) wit = waypoints.begin();

        } while(*wit != *pit);
        total_dist += cur_dist;
        pit++;
    }

    std::cout << "Total: " << total_dist << std::endl;


}
