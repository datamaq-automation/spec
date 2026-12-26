// lib/adapters/include/adapters/salud/presenters/salud_presenter.hpp
#pragma once

#include <array>
#include <cstddef>
#include <optional>
#include <string_view>

#include "domain/salud/estado_salud.hpp"

namespace adapters::salud {

using BufferJson = std::array<char, 96>;

// Escribe el JSON en `destino` sin usar heap. Devuelve nullopt si falla o no entra completo.
[[nodiscard]] std::optional<std::string_view> formatear_json(
    const domain::salud::EstadoSalud& estado, BufferJson& destino);

}  // namespace adapters::salud
