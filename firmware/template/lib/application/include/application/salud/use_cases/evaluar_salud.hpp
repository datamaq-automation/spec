// lib/application/include/application/salud/use_cases/evaluar_salud.hpp
#pragma once

#include <cstdint>

#include "domain/salud/estado_salud.hpp"
#include "domain/salud/ports.hpp"

namespace application::salud {

struct EvaluarSaludRequest {
    std::uint32_t heap_minimo_bytes;
};

class EvaluarSaludUseCase {
public:
    explicit EvaluarSaludUseCase(const domain::salud::SistemaGateway& sistema)
        : sistema_{sistema} {}

    [[nodiscard]] domain::salud::EstadoSalud execute(const EvaluarSaludRequest& request) const;

private:
    const domain::salud::SistemaGateway& sistema_;
};

}  // namespace application::salud
