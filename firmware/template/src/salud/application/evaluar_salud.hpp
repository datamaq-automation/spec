// src/salud/application/evaluar_salud.hpp
#pragma once

#include <cstdint>

#include "salud/domain/estado_salud.hpp"
#include "salud/domain/ports.hpp"

namespace salud::application {

struct EvaluarSaludRequest {
    std::uint32_t heap_minimo_bytes;
};

class EvaluarSaludUseCase {
public:
    explicit EvaluarSaludUseCase(const domain::SistemaGateway& sistema) : sistema_{sistema} {}

    [[nodiscard]] domain::EstadoSalud execute(const EvaluarSaludRequest& request) const;

private:
    const domain::SistemaGateway& sistema_;
};

}  // namespace salud::application
