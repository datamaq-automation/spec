// lib/adapters/src/salud/presenters/salud_presenter.cpp
#include "adapters/salud/presenters/salud_presenter.hpp"

#include <cinttypes>
#include <cstdio>

namespace adapters::salud {

std::optional<std::string_view> formatear_json(const domain::salud::EstadoSalud& estado,
                                               BufferJson& destino) {
    const char* nivel = estado.nivel == domain::salud::NivelSalud::Ok ? "ok" : "degradado";
    const int escritos =
        std::snprintf(destino.data(), destino.size(),
                      R"({"estado":"%s","uptime_ms":%)" PRIu64 R"(,"heap_libre":%)" PRIu32 "}",
                      nivel, estado.uptime_ms, estado.heap_libre_bytes);
    if (escritos < 0 || static_cast<std::size_t>(escritos) >= destino.size()) {
        return std::nullopt;
    }
    return std::string_view{destino.data(), static_cast<std::size_t>(escritos)};
}

}  // namespace adapters::salud
