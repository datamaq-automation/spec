// src/salud/adapters/salud_presenter.cpp
#include "salud/adapters/salud_presenter.hpp"

#include <cinttypes>
#include <cstdio>

namespace salud::adapters {

std::optional<std::string_view> formatear_json(const domain::EstadoSalud& estado,
                                               BufferJson& destino) {
    const char* nivel = estado.nivel == domain::NivelSalud::Ok ? "ok" : "degradado";
    const int escritos =
        std::snprintf(destino.data(), destino.size(),
                      R"({"estado":"%s","uptime_ms":%)" PRIu64 R"(,"heap_libre":%)" PRIu32 "}",
                      nivel, estado.uptime_ms, estado.heap_libre_bytes);
    if (escritos < 0 || static_cast<std::size_t>(escritos) >= destino.size()) {
        return std::nullopt;
    }
    return std::string_view{destino.data(), static_cast<std::size_t>(escritos)};
}

}  // namespace salud::adapters
