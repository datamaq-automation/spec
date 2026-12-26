// src/salud/domain/ports.hpp
#pragma once

#include <cstdint>

namespace salud::domain {

class SistemaGateway {
public:
    virtual ~SistemaGateway() = default;

    [[nodiscard]] virtual std::uint64_t uptime_ms() const = 0;
    [[nodiscard]] virtual std::uint32_t heap_libre_bytes() const = 0;
};

}  // namespace salud::domain
