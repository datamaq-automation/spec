// src/config.hpp
// Parámetros y pines de la placa. Solo src/ incluye este archivo.
#pragma once

#include <cstdint>

namespace config {

inline constexpr std::uint32_t kBaudios = 115200;
inline constexpr std::uint32_t kPeriodoSaludMs = 10000;
inline constexpr std::uint32_t kHeapMinimoBytes = 32768;

}  // namespace config
