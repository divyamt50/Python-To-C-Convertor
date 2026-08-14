#include <cmath>
#include <iostream>

const long long N = 50000000;
const double dx = 0.000001;

int main() {
    double total = 0.0;

    for (long long i = 1; i <= N; i++) {
        double x = i * dx;
        total += std::sin(x) * std::cos(x) + std::sqrt(x) + std::log(x + 1) + x * x;
    }

    std::cout << total << std::endl;

    return 0;
}