// lib/infrastructure/include/infrastructure/sistema/arduino_sistema_gateway.hpp
#pragma once

#include <cstdint>

#include "domain/salud/ports.hpp"

namespace infrastructure::sistema {

class ArduinoSistemaGateway final : public domain::salud::SistemaGateway {
public:
    [[nodiscard]] std::uint64_t uptime_ms() const override;
    [[nodiscard]] std::uint32_t heap_libre_bytes() const override;
};

}  // namespace infrastructure::sistema
