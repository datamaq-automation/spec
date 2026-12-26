// lib/domain/src/salud/estado_salud.cpp
#include "domain/salud/estado_salud.hpp"

namespace domain::salud {

EstadoSalud evaluar_estado(std::uint64_t uptime_ms, std::uint32_t heap_libre_bytes,
                           std::uint32_t heap_minimo_bytes) {
    const auto nivel =
        heap_libre_bytes >= heap_minimo_bytes ? NivelSalud::Ok : NivelSalud::Degradado;
    return EstadoSalud{nivel, uptime_ms, heap_libre_bytes};
}

}  // namespace domain::salud
