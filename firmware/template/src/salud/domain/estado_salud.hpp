// src/salud/domain/estado_salud.hpp
#pragma once

#include <cstdint>

namespace salud::domain {

enum class NivelSalud : std::uint8_t { Ok, Degradado };

struct EstadoSalud {
    NivelSalud nivel;
    std::uint64_t uptime_ms;
    std::uint32_t heap_libre_bytes;
};

[[nodiscard]] EstadoSalud evaluar_estado(std::uint64_t uptime_ms, std::uint32_t heap_libre_bytes,
                                         std::uint32_t heap_minimo_bytes);

}  // namespace salud::domain
