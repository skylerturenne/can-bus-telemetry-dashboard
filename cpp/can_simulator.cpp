#include <iostream>
#include <thread>
#include <chrono>
#include <random>

int main() {
    std::random_device rd;
    std::mt19937 gen(rd());

    std::uniform_int_distribution<> rpm(800, 6500);
    std::uniform_int_distribution<> speed(0, 120);
    std::uniform_int_distribution<> throttle(0, 100);
    std::uniform_int_distribution<> coolant(170, 220);

    while (true) {
        std::cout << "100," << rpm(gen) << std::endl;
        std::cout << "101," << speed(gen) << std::endl;
        std::cout << "102," << throttle(gen) << std::endl;
        std::cout << "103," << coolant(gen) << std::endl;

        std::this_thread::sleep_for(std::chrono::milliseconds(500));
    }

    return 0;
}
