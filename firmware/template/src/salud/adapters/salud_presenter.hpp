// src/salud/adapters/salud_presenter.hpp
#pragma once

#include <array>
#include <cstddef>
#include <optional>
#include <string_view>

#include "salud/domain/estado_salud.hpp"

namespace salud::adapters {

using BufferJson = std::array<char, 96>;

// Escribe el JSON en `destino` sin usar heap. Devuelve nullopt si falla o no entra completo.
[[nodiscard]] std::optional<std::string_view> formatear_json(const domain::EstadoSalud& estado,
                                                             BufferJson& destino);

}  // namespace salud::adapters
