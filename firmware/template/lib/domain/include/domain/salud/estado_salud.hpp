// lib/domain/include/domain/salud/estado_salud.hpp
#pragma once

#include <cstdint>

namespace domain::salud {

enum class NivelSalud : std::uint8_t { Ok, Degradado };

struct EstadoSalud {
    NivelSalud nivel;
    std::uint64_t uptime_ms;
    std::uint32_t heap_libre_bytes;
};

[[nodiscard]] EstadoSalud evaluar_estado(std::uint64_t uptime_ms, std::uint32_t heap_libre_bytes,
                                         std::uint32_t heap_minimo_bytes);

}  // namespace domain::salud
