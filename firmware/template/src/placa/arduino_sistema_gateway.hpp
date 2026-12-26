// src/placa/arduino_sistema_gateway.hpp
#pragma once

#include <cstdint>

#include "salud/domain/ports.hpp"

namespace placa {

class ArduinoSistemaGateway final : public salud::domain::SistemaGateway {
public:
    [[nodiscard]] std::uint64_t uptime_ms() const override;
    [[nodiscard]] std::uint32_t heap_libre_bytes() const override;
};

}  // namespace placa
