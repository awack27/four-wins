# Build-Konfiguration für "Vier Gewinnt" in C++ (GitHub-Issue #3).
# Gemäß PlanningCpp.md: CMake, Projekt four_wins_cpp, Standard C++17,
# Ziel four_wins aus allen .cpp-Dateien.
cmake_minimum_required(VERSION 3.10)

project(four_wins_cpp LANGUAGES CXX)

# C++17 als Standard (keine Compiler-Extensions).
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Ziel "four_wins" aus allen .cpp-Dateien des Projekts.
add_executable(four_wins
    main.cpp
    board.cpp
    game.cpp
    input.cpp
)
